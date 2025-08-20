from ..model import ScoreInput, GradeReport
from ..utils import get_grade_and_status
from fastapi import APIRouter, HTTPException
import asyncio
import json
from dotenv import load_dotenv
import os

load_dotenv()

router = APIRouter(prefix="/gen", tags=["Generate Comments"])


async def generate_ai_comments(
    student_name: str, subject: str, score: int, grade: str, status: str
):

    prompt = f"""
    You are a helpful school teacher writing report card comments.
    For a student named {student_name} who scored {score}/100 in {subject} (Grade: {grade}, Status: {status}),
    generate two comments.

    Provide the output as a single, clean JSON object with two keys:
    1. "teacher_comment": A brief, constructive, and encouraging comment from the subject teacher.
    2. "head_teacher_comment": A brief, formal, and motivating comment from the head teacher.
    """

    chatHistory = [{"role": "user", "parts": [{"text": prompt}]}]

    generationConfig = {
        "responseMimeType": "application/json",
    }
    payload = {"contents": chatHistory, "generationConfig": generationConfig}
    apiKey = os.environ.get("API_KEY")
    apiUrl = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-05-20:generateContent?key={apiKey}"

    max_retries = 5
    delay = 1
    for attempt in range(max_retries):
        try:
            response = await asyncio.to_thread(
                lambda: __import__("requests").post(
                    apiUrl, headers={"Content-Type": "application/json"}, json=payload
                )
            )
            response.raise_for_status()

            result = response.json()

            if (
                result.get("candidates")
                and result["candidates"][0].get("content")
                and result["candidates"][0]["content"].get("parts")
                and result["candidates"][0]["content"]["parts"][0].get("text")
            ):

                # The response text should be a JSON string, so we parse it.
                comment_text = result["candidates"][0]["content"]["parts"][0]["text"]
                return json.loads(comment_text)
            else:
                print(f"Unexpected API response structure: {result}")

        except Exception as e:
            print(f"Attempt {attempt + 1} failed: {e}")
            if attempt < max_retries - 1:
                await asyncio.sleep(delay)
                delay *= 2
            else:
                # If all retries fail, return a dictionary with error messages.
                return {
                    "teacher_comment": "Error: Could not generate teacher comment.",
                    "head_teacher_comment": "Error: Could not generate head teacher comment.",
                }

    # Fallback return
    return {
        "teacher_comment": "Failed to generate AI comment after multiple attempts.",
        "head_teacher_comment": "Failed to generate AI comment after multiple attempts.",
    }


# --- API Endpoint ---
@router.post("/comment/", response_model=GradeReport)
async def generate_grade_report(input_data: ScoreInput):

    score = input_data.score
    student_name = input_data.student_name
    subject = input_data.subject

    grade, status = get_grade_and_status(score)

    try:
        comments = await generate_ai_comments(
            student_name, subject, score, grade, status
        )
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to process AI comments: {e}"
        )

    # Create and return the final report
    report = GradeReport(
        student_name=student_name,
        subject=subject,
        score=score,
        grade=grade,
        status=status,
        teacher_comment=comments.get("teacher_comment", "No comment available."),
        head_teacher_comment=comments.get(
            "head_teacher_comment", "No comment available."
        ),
    )
    return report

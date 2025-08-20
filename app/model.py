# Input model
from pydantic import BaseModel, Field


class ScoreInput(BaseModel):
    student_name: str = Field(..., description="The name of the student.")
    subject: str = Field(..., description="The subject for the grade report.")
    score: int = Field(
        ..., ge=0, le=100, description="The student's score, must be between 0 and 100."
    )


class GradeReport(BaseModel):
    student_name: str
    subject: str
    score: int
    grade: str
    status: str
    teacher_comment: str
    head_teacher_comment: str

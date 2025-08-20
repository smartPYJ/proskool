import random


def get_grade_and_status(score: int):
    statuses = {
        "A": ["Excellent", "Outstanding", "Superb work", "Keep it up"],
        "B": ["Good", "Well done", "Nice effort", "Above average"],
        "C": [
            "Average",
            "Satisfactory",
            "Fair performance",
            "Needs slight improvement",
        ],
        "D": ["Pass", "You made it", "Work harder", "Barely passed"],
        "E": [
            "Fail",
            "Below expectation",
            "Needs serious improvement",
            "Weak performance",
        ],
        "F": ["Fail", "Poor performance", "Very weak", "Try again with more effort"],
    }

    if 70 <= score <= 100:
        grade = "A"
    elif 61 <= score < 70:
        grade = "B"
    elif 51 <= score < 61:
        grade = "C"
    elif 45 <= score < 51:
        grade = "D"
    elif 40 <= score < 45:
        grade = "E"
    else:
        grade = "F"

    return grade, random.choice(statuses[grade])

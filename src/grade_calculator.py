def calculate_percentage(marks_obtained: float, total_marks: float) -> float:
    """Calculate percentage from obtained and total marks."""
    if total_marks <= 0:
        raise ValueError("Total marks must be greater than zero")
    if marks_obtained < 0 or marks_obtained > total_marks:
        raise ValueError("Marks obtained must be between 0 and total marks")
    return round((marks_obtained / total_marks) * 100, 2)


def assign_grade(percentage: float) -> str:
    """Assign a letter grade based on percentage."""
    if percentage >= 90:
        return "A+"
    elif percentage >= 75:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 40:
        return "C"
    else:
        return "F"

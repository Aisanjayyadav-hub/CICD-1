from src.grade_calculator import calculate_percentage, assign_grade


def main():
    students = [
        {"name": "Aarav", "obtained": 465, "total": 500},
        {"name": "Priya", "obtained": 395, "total": 500},
        {"name": "Rohan", "obtained": 280, "total": 500},
        {"name": "Neha", "obtained": 175, "total": 500},
    ]

    print("================================================")
    print("     STUDENT GRADE REPORT - LIVE CD OUTPUT      ")
    print("================================================")
    for student in students:
        pct = calculate_percentage(student["obtained"], student["total"])
        grade = assign_grade(pct)
        print(f"Student: {student['name']:<8} | Percentage: {pct:>6}% | Grade: {grade}")
    print("================================================")


if __name__ == "__main__":
    main()

def get_valid_mark(subject_num: int) -> float:
    while True:
        try:
            mark = float(input(f"Enter marks for subject {subject_num} (0-100): "))
            if 0 <= mark <= 100:
                return mark
            print("Invalid input: Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input: Please enter a numeric value.")


def calculate_grade(percentage: float, marks: list[float]) -> str:
    # Fail if any individual subject is below 40
    if any(mark < 40 for mark in marks):
        return "Fail"
    if percentage >= 90:
        return "A+"
    if percentage >= 80:
        return "A"
    if percentage >= 70:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 40:
        return "D"
    return "Fail"


def main() -> None:
    print("STUDENT GRADE CALCULATOR")
    name = input("Enter student name: ").strip() or "Unknown Student"

    marks = [get_valid_mark(i) for i in range(1, 6)]
    total = sum(marks)
    percentage = total / len(marks)
    grade = calculate_grade(percentage, marks)

    print("\n----- RESULT -----")
    print(f"Student: {name}")
    print(f"Total Marks: {total:.2f} / 500")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")


if __name__ == "__main__":
    main()

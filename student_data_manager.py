# Title: Student Data Manager

def main():
    students = {
        "A": 85,
        "B": 92,
        "C": 78,
        "D": 88,
        "E": 95
    }

    # Topper
    topper = max(students, key=students.get)
    print("Topper:", topper, students[topper])

    # Average
    avg = sum(students.values()) / len(students)
    print("Class Average:", avg)

    # Grades
    print("\nGrades:")
    for name, marks in students.items():
        if marks >= 90:
            grade = "A"
        elif marks >= 75:
            grade = "B"
        else:
            grade = "C"

        print(name, ":", grade)

if __name__ == "__main__":
    main()
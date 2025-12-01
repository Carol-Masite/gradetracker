grades = {}

def add_grade():
    name = input("Enter student name: ")
    grade = float(input("Enter student grade: "))
    grades[name] = grade
    print("Grade added.")

def view_grades():
    if not grades:
        print("No grades recorded.")
    else:
        for student, grade in grades.items():
            print(f"{student}: {grade}")

def main():
    while True:
        print("\n--- Student Grade Tracker ---")
        print("1. Add grade")
        print("2. View grades")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            add_grade()
        elif choice == "2":
            view_grades()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
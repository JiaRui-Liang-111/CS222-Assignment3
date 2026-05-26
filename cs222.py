def load_students(filename):
    """Read the file and store student data in a dictionary."""
    students = {}
    try:
        with open(filename, 'r') as f:
            for line in f:
                line = line.strip()
                if line:
                    parts = line.split(',')
                    if len(parts) == 5:
                        student_id, last_name, first_name, major, gpa = parts
                        students[student_id] = [last_name, first_name, major, gpa]
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    return students


def print_student(student_id, info):
    """Print all 5 fields for a student."""
    last_name, first_name, major, gpa = info
    print(f"ID: {student_id}, Last Name: {last_name}, First Name: {first_name}, Major: {major}, GPA: {gpa}")


def search_by_last_name(students):
    """Search for students by last name."""
    last_name = input("Enter last name to search for: ").strip()
    found = False
    for student_id, info in students.items():
        if info[0].lower() == last_name.lower():
            print_student(student_id, info)
            found = True
    if not found:
        print(f"No students found with last name '{last_name}'.")


def search_by_major(students):
    """Search for students by major."""
    major = input("Enter major to search for: ").strip()
    found = False
    for student_id, info in students.items():
        if info[2].lower() == major.lower():
            print_student(student_id, info)
            found = True
    if not found:
        print(f"No students found with major '{major}'.")


def main():
    filename = "students.txt"
    students = load_students(filename)

    if not students:
        print("No student data loaded. Please check the file.")
        return

    print(f"Successfully loaded {len(students)} student(s).\n")

    while True:
        print("\nChoose an option:")
        print("1) Search by Last Name")
        print("2) Search by Major")
        print("3) Quit")

        choice = input("Enter your choice: ").strip()

        if choice == '1':
            search_by_last_name(students)
        elif choice == '2':
            search_by_major(students)
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
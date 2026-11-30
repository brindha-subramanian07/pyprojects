import csv


class StudentManager:

    def __init__(self):
        self.filename = "students.csv"

    # Load student records
    def load_students(self):

        try:
            with open(self.filename, "r", newline="", encoding="utf-8") as file:
                students = list(csv.DictReader(file))

            for student in students:
                student["marks"] = float(student["marks"])

            return students

        except FileNotFoundError:
            print("Student CSV file not found.")
            return []

        except (ValueError, KeyError):
            print("Invalid student data. Check the CSV columns and marks.")
            return []

    # Display all students
    def show_students(self):

        students = self.load_students()

        if not students:
            return "No student records found."

        result = "\n----- STUDENT RECORDS -----\n"

        for student in students:
            result += (
                f"\nName: {student['name']}"
                f"\nDepartment: {student['department']}"
                f"\nMarks: {student['marks']:g}\n"
            )

        return result

    # Search student by name
    def search_student(self, name):

        students = self.load_students()
        matches = [
            student for student in students
            if name.lower() in student["name"].lower()
        ]

        if not matches:
            return f"No student found with the name '{name}'."

        result = "\n----- SEARCH RESULTS -----\n"

        for student in matches:
            result += (
                f"\nName: {student['name']}"
                f"\nDepartment: {student['department']}"
                f"\nMarks: {student['marks']:g}\n"
            )

        return result

    # Find topper
    def find_topper(self):

        students = self.load_students()

        if not students:
            return "No student records available."

        topper = max(students, key=lambda student: student["marks"])

        return (
            "\n----- CLASS TOPPER -----"
            f"\nName: {topper['name']}"
            f"\nDepartment: {topper['department']}"
            f"\nMarks: {topper['marks']:g}"
        )

    # Find lowest scorer
    def find_lowest(self):

        students = self.load_students()

        if not students:
            return "No student records available."

        lowest = min(students, key=lambda student: student["marks"])

        return (
            "\n----- LOWEST SCORER -----"
            f"\nName: {lowest['name']}"
            f"\nDepartment: {lowest['department']}"
            f"\nMarks: {lowest['marks']:g}"
        )

    # Calculate class average
    def calculate_average(self):

        students = self.load_students()

        if not students:
            return "No student records available."

        average = sum(student["marks"] for student in students) / len(students)

        return f"Class Average: {average:.2f}"

    # Filter students by department
    def department_students(self, department):

        students = self.load_students()

        matches = [
            student for student in students
            if department.lower() == student["department"].lower()
        ]

        if not matches:
            return f"No students found in the {department} department."

        result = f"\n----- {department.upper()} STUDENTS -----\n"

        for student in matches:
            result += (
                f"\nName: {student['name']}"
                f"\nMarks: {student['marks']:g}\n"
            )

        return result

    # Individual student report
    def student_report(self, name):

        students = self.load_students()

        matches = [
            student for student in students
            if name.lower() == student["name"].lower()
        ]

        if not matches:
            return f"No student found with the name '{name}'."

        student = matches[0]

        return (
            "\n----- STUDENT REPORT -----"
            f"\nName: {student['name']}"
            f"\nDepartment: {student['department']}"
            f"\nMarks: {student['marks']:g}"
        )

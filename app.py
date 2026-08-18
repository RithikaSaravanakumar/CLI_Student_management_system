from student_manager import StudentManager
import sys


def input_marks(prompt: str):
    raw = input(prompt).strip()
    if not raw:
        return []
    parts = [p.strip() for p in raw.split(",") if p.strip()]
    return [float(x) for x in parts]


def print_student(s):
    print("------------------------------")
    print(f"ID: {s.get('id')}")
    print(f"Name: {s.get('name')}")
    print(f"Age: {s.get('age')}")
    print(f"Email: {s.get('email')}")
    print(f"Course: {s.get('course')}")
    print(f"Marks: {s.get('marks')}")
    print(f"Total: {s.get('total')}")
    print(f"Average: {s.get('average'):.2f}")
    print(f"Grade: {s.get('grade')}")
    print("------------------------------")


def menu():
    mgr = StudentManager()
    while True:
        print("================================")
        print("     STUDENT MANAGEMENT SYSTEM")
        print("================================")
        print()
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. Search Student")
        print("5. Display All Students")
        print("6. Calculate Grade")
        print("7. Exit")
        print()
        choice = input("Enter your choice: ").strip()
        try:
            if choice == "1":
                sid = input("Student ID: ").strip()
                name = input("Name: ").strip()
                age = input("Age: ").strip()
                email = input("Email: ").strip()
                course = input("Course: ").strip()
                marks = input_marks("Marks (comma-separated): ")
                mgr.add_student({
                    "id": sid,
                    "name": name,
                    "age": age,
                    "email": email,
                    "course": course,
                    "marks": marks,
                })
                print("Student added.")

            elif choice == "2":
                sid = input("Enter Student ID to update: ").strip()
                student = mgr.search_by_id(sid)
                if not student:
                    print("Student not found.")
                    continue
                print("Leave blank to keep current value")
                name = input(f"Name [{student.get('name')}]: ").strip() or student.get('name')
                age = input(f"Age [{student.get('age')}]: ").strip() or student.get('age')
                email = input(f"Email [{student.get('email')}]: ").strip() or student.get('email')
                course = input(f"Course [{student.get('course')}]: ").strip() or student.get('course')
                marks_raw = input(f"Marks (comma-separated) [{','.join(map(str, student.get('marks', [])))}]: ").strip()
                marks = [float(x) for x in marks_raw.split(",")] if marks_raw else student.get('marks', [])
                mgr.update_student(sid, {"name": name, "age": age, "email": email, "course": course, "marks": marks})
                print("Student updated.")

            elif choice == "3":
                sid = input("Enter Student ID to delete: ").strip()
                student = mgr.search_by_id(sid)
                if not student:
                    print("Student not found.")
                    continue
                confirm = input(f"Delete {student.get('name')} (y/N)? ").strip().lower()
                if confirm == "y":
                    mgr.delete_student(sid)
                    print("Student deleted.")

            elif choice == "4":
                sub = input("Search by (1) ID or (2) Name? ").strip()
                if sub == "1":
                    sid = input("Enter ID: ").strip()
                    student = mgr.search_by_id(sid)
                    if student:
                        print_student(student)
                    else:
                        print("No student found.")
                else:
                    name = input("Enter name to search: ").strip()
                    results = mgr.search_by_name(name)
                    if results:
                        for s in results:
                            print_student(s)
                    else:
                        print("No matching students.")

            elif choice == "5":
                all_students = mgr.list_students()
                if not all_students:
                    print("No student records.")
                else:
                    for s in all_students:
                        print_student(s)

            elif choice == "6":
                sid = input("Enter Student ID to calculate grade: ").strip()
                student = mgr.search_by_id(sid)
                if not student:
                    print("Student not found.")
                    continue
                total, avg = mgr.calculate_total_and_average(student.get('marks', []))
                grade = mgr.grade_from_avg(avg)
                print(f"Total: {total}, Average: {avg:.2f}, Grade: {grade}")

            elif choice == "7":
                print("Goodbye.")
                sys.exit(0)
            else:
                print("Invalid choice. Try again.")
        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    menu()

from utils import clear_screen, pause
from students import add_student, view_all_students, view_student_details, update_student, delete_student
from courses import add_course, view_all_courses, update_course
from registrations import register_student_for_course, view_course_enrollment, drop_course

def main_menu():
    while True:
        clear_screen()
        print("=== STUDENT COURSE REGISTRATION SYSTEM ===\n")
        print("1. Register as a New Student in the System")
        print("2. Add a New Course to the System")
        print("3. View the List of All Registered Students")
        print("4. View All Available Courses")
        print("5. Register a Student for One or More Courses")
        print("6. View All Courses a Particular Student Has Registered For")
        print("7. See Which Students Are Enrolled in a Specific Course")
        print("8. Update a Student's Personal Information")
        print("9. Update Course Details")
        print("10. Drop a Course That a Student Is Registered For")
        print("11. Delete a Student from the System (including all their course registrations)")
        print("0. Exit")
        
        choice = input("\nEnter your choice: ").strip()
        
        if choice == "1":
            add_student()
        elif choice == "2":
            add_course()
        elif choice == "3":
            view_all_students()
        elif choice == "4":
            view_all_courses()
        elif choice == "5":
            register_student_for_course()
        elif choice == "6":
            view_student_details()
        elif choice == "7":
            view_course_enrollment()
        elif choice == "8":
            update_student()
        elif choice == "9":
            update_course()
        elif choice == "10":
            drop_course()
        elif choice == "11":
            delete_student()
        elif choice == "0":
            print("\nThank you for using the system. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
            pause()

if __name__ == "__main__":
    main_menu()
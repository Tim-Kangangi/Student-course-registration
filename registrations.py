from utils import load_data, save_data, clear_screen, pause

def register_student_for_course():
    clear_screen()
    print("=== Register a Student for One or More Courses ===\n")
    
    data = load_data()
    students = data["students"]
    courses = data["courses"]
    
    sid = input("Student ID: ").strip().upper()
    if sid not in students:
        print("Student not found.")
        pause()
        return
    
    print("Enter course IDs one by one. Type 'done' when finished.")
    while True:
        cid = input("Course ID (or 'done'): ").strip().upper()
        if cid == "DONE":
            break
        if cid not in courses:
            print("Course not found.")
            continue
        if cid in students[sid]["courses"]:
            print("Already registered.")
            continue
        
        students[sid]["courses"].append(cid)
        courses[cid].setdefault("students", []).append(sid)
        print(f"Added: {courses[cid]['title']}")
    
    save_data(data)
    print("Registration done!")
    pause()

def view_course_enrollment():
    clear_screen()
    print("=== Students Enrolled in a Specific Course ===\n")
    
    cid = input("Course ID: ").strip().upper()
    
    data = load_data()
    courses = data["courses"]
    students = data["students"]
    
    if cid not in courses:
        print("Course not found.")
        pause()
        return
    
    course = courses[cid]
    print(f"\nEnrolled in {course['title']}:\n")
    
    if not course.get("students"):
        print("No students enrolled yet.")
    else:
        for sid in course["students"]:
            if sid in students:
                print(f"{sid} - {students[sid]['name']}")
    
    pause()

def drop_course():
    clear_screen()
    print("=== Drop a Course ===\n")
    
    sid = input("Student ID: ").strip().upper()
    cid = input("Course ID to drop: ").strip().upper()
    
    data = load_data()
    students = data["students"]
    courses = data["courses"]
    
    if sid not in students or cid not in courses:
        print("Invalid ID.")
        pause()
        return
    
    if cid not in students[sid]["courses"]:
        print("Student not registered for this course.")
        pause()
        return
    
    students[sid]["courses"].remove(cid)
    if sid in courses[cid].get("students", []):
        courses[cid]["students"].remove(sid)
    
    save_data(data)
    print("Course dropped successfully.")
    pause()
from utils import load_data, save_data, clear_screen, pause

def add_student():
    clear_screen()
    print("=== Register New Student ===\n")
    
    data = load_data()
    students = data["students"]
    
    student_id = f"STU{len(students) + 1:03d}"
    
    name = input("Full name: ").strip()
    if not name:
        print("Name is required!")
        pause()
        return
    
    email = input("Email: ").strip()
    year = input("Year of study: ").strip()
    
    students[student_id] = {
        "name": name,
        "email": email,
        "year": year,
        "courses": []
    }
    
    save_data(data)
    print(f"Added! Student ID: {student_id}")
    pause()

def view_all_students():
    clear_screen()
    print("=== All Registered Students ===\n")
    
    data = load_data()
    if not data["students"]:
        print("No students yet.")
        pause()
        return
    
    for sid, info in data["students"].items():
        print(f"{sid} | {info['name']} | {info.get('email', '')} | Year {info.get('year', '')}")
    
    pause()

def view_student_details():
    clear_screen()
    print("=== Student's Registered Courses ===\n")
    
    sid = input("Student ID: ").strip().upper()
    data = load_data()
    
    if sid not in data["students"]:
        print("Student not found.")
        pause()
        return
    
    student = data["students"][sid]
    print(f"\nCourses for {student['name']}:\n")
    
    if not student.get("courses"):
        print("No courses yet.")
    else:
        for cid in student["courses"]:
            course = data["courses"].get(cid, {})
            print(f"{cid} - {course.get('title', 'Unknown')}")
    
    pause()

def update_student():
    clear_screen()
    print("=== Update Student Info ===\n")
    
    sid = input("Student ID: ").strip().upper()
    data = load_data()
    
    if sid not in data["students"]:
        print("Student not found.")
        pause()
        return
    
    s = data["students"][sid]
    print(f"Current: {s['name']} | {s.get('email')} | Year {s.get('year')}")
    
    name = input("New name (enter to skip): ").strip()
    if name: s['name'] = name
    email = input("New email (enter to skip): ").strip()
    if email: s['email'] = email
    year = input("New year (enter to skip): ").strip()
    if year: s['year'] = year
    
    save_data(data)
    print("Updated.")
    pause()

def delete_student():
    clear_screen()
    print("=== Delete Student ===\n")
    
    sid = input("Student ID: ").strip().upper()
    data = load_data()
    
    if sid not in data["students"]:
        print("Student not found.")
        pause()
        return
    
    name = data["students"][sid]['name']
    if input(f"Delete {name}? (yes/no): ").lower() != "yes":
        print("Cancelled.")
        pause()
        return
    
    # Clean registrations
    for course in data["courses"].values():
        if sid in course.get("students", []):
            course["students"].remove(sid)
    
    del data["students"][sid]
    save_data(data)
    print(f"{name} deleted.")
    pause()
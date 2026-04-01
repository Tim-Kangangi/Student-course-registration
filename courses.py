from utils import load_data, save_data, clear_screen, pause

def add_course():
    clear_screen()
    print("=== Add a New Course to the System ===\n")
    
    data = load_data()
    courses = data["courses"]
    
    course_id = f"CRS{len(courses) + 1:03d}"
    
    title = input("Course title: ").strip()
    if not title:
        print("Title is required!")
        pause()
        return
    
    instructor = input("Instructor name: ").strip()
    credits = input("Credits: ").strip()
    
    courses[course_id] = {
        "title": title,
        "instructor": instructor,
        "credits": credits,
        "students": []
    }
    
    save_data(data)
    print(f"New course added! ID: {course_id} - {title}")
    pause()

def view_all_courses():
    clear_screen()
    print("=== View All Available Courses ===\n")
    
    data = load_data()
    courses = data["courses"]
    
    if not courses:
        print("No courses added yet.")
        pause()
        return
    
    for cid, info in courses.items():
        enrolled = len(info.get("students", []))
        print(f"{cid} | {info['title']} | {info['instructor']} | Credits: {info['credits']} | Enrolled: {enrolled}")
    
    pause()

def update_course():
    clear_screen()
    print("=== Update Course Details ===\n")
    
    cid = input("Course ID: ").strip().upper()
    
    data = load_data()
    courses = data["courses"]
    
    if cid not in courses:
        print("Course not found.")
        pause()
        return
    
    print("Current details:")
    print(f"Title      : {courses[cid]['title']}")
    print(f"Instructor : {courses[cid]['instructor']}")
    print(f"Credits    : {courses[cid]['credits']}")
    
    title = input("\nNew title (press enter to keep): ").strip()
    if title:
        courses[cid]['title'] = title
    instructor = input("New instructor (press enter to keep): ").strip()
    if instructor:
        courses[cid]['instructor'] = instructor
    credits = input("New credits (press enter to keep): ").strip()
    if credits:
        courses[cid]['credits'] = credits
    
    save_data(data)
    print("Course details have been updated.")
    pause()
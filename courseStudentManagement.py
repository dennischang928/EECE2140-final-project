from registration import clean_id, register_course, drop_course

# List of classes and their information
courses = [
    {
        "id": "ECE101",
        "name": "Intro to Electrical Engineering",
        "credits": 4,
        "instructor": "Prof. A",
        "capacity": 30,
        "enrolled": 30,
        "meeting": "Mon/Wed 9:00-10:15",
        "prerequisites": [],
    },
    {
        "id": "ECE102",
        "name": "Fundamentals of Programming",
        "credits": 4,
        "instructor": "Prof. B",
        "capacity": 24,
        "enrolled": 18,
        "meeting": "Tue/Thu 11:00-12:50",
        "prerequisites": ["ECE101"],
    },
    {
        "id": "ECE201",
        "name": "Circuits",
        "credits": 4,
        "instructor": "Prof. C",
        "capacity": 20,
        "enrolled": 14,
        "meeting": "Mon/Wed 1:00-2:50",
        "prerequisites": ["ECE101"],
    },
    {
        "id": "ECE220",
        "name": "Embedded Design",
        "credits": 3,
        "instructor": "Prof. D",
        "capacity": 18,
        "enrolled": 18,
        "meeting": "Fri 9:00-11:50",
        "prerequisites": ["ECE102", "ECE201"],
    },
]

# List of students
students = [
    {
        "id": "010101",
        "name": "Jane Doe",
        "year": "Freshman",
        "completed": [],
        "registered": ["ECE101"],
    },
    {
        "id": "010122",
        "name": "John Doe",
        "year": "Sophomore",
        "completed": ["ECE101"],
        "registered": ["ECE102", "ECE201"],
    },
    {
        "id": "011213",
        "name": "Chris Doe",
        "year": "Junior",
        "completed": ["ECE101", "ECE102", "ECE201"],
        "registered": ["ECE220"],
    },
]
# Calculate how many seats are available
def calculate_remaining_seats(course):
    return course["capacity"] - course["enrolled"]

# Create string with prerequisites of course
def get_prerequisite_names(course):
    if len(course["prerequisites"]) == 0:
        return "None"

    result = ""
    for prerequisite in course["prerequisites"]:
        if result != "":
            result = result + ", "
        result = result + prerequisite
    return result

# Print available course and their information
def display_available_courses(courses):
    if not courses:
        print("No courses are currently available.")
        return

    print("\nAvailable Courses")

    # Print each course's details as its own block
    for course in courses:
        print("Course ID:        ", course["id"])
        print("Course name:      ", course["name"])
        print("Credits:          ", course["credits"])
        print("Instructor:       ", course["instructor"])
        print("Capacity:         ", course["capacity"])
        print("Enrolled:         ", course["enrolled"])
        print("Remaining seats:  ", calculate_remaining_seats(course))
        print("Meeting day/time: ", course["meeting"])
        print("Prerequisites:    ", get_prerequisite_names(course))
        print("\n\n")
    print("\n")

# Select the student
def select_student(students):
    input_id = clean_id(input("Enter student ID: "))

    for student in students:
        if student["id"] == input_id:
            print("Selected ", student["name"])
            return student

    print("Student does not have this ID")
    return None

# Find courses with matching ID from input
def search_course_name(courses):
    search = input("Enter course ID or name: ")
    results = []
    for course in courses:
        if course["id"] == search or course["name"] == search:
            results.append(course)
    return results

# Find courses based on available seats left
def filter_by_seat(courses):
    results = []
    for course in courses:
        if calculate_remaining_seats(course) > 0:
            results.append(course)
    return results

# Find by credits that the user enters
def filter_by_credits(courses):
    credits = input("Enter number of credits ")
    results = []
    for course in courses:
        if str(course["credits"]) == credits:
            results.append(course)
    return results

# Find courses based on the day the user enters
def filter_by_day(courses):
    day = input("Enter meeting day: ")
    results = []
    for course in courses:
        if day in course["meeting"]:
            results.append(course)
    return results

# Search and filter courses then display based on input
def search_courses(courses):
    print("\nSearch and Filter Courses")
    print("1. Search by course ID or name")
    print("2. Show only courses with available seats")
    print("3. Filter by credit hours")
    print("4. Filter by meeting day")
    choice = input("\nChoose an option: ")

    if choice == "1":
        results = search_course_name(courses)
    elif choice == "2":
        results = filter_by_seat(courses)
    elif choice == "3":
        results = filter_by_credits(courses)
    elif choice == "4":
        results = filter_by_day(courses)
    else:
        print("Invalid choice.")
        return

    if len(results) == 0:
        print("No matching courses found.")
    else:
        display_available_courses(results)

    

def main():
    current_student = None

    while True:
        print("\nCourse Management")
        print("1. Display available courses")
        print("2. Select student")
        print("3. Search and filter courses")
        print("4. Register for a course")
        print("5. Drop a course")
        print("Q. Quit")
        choice = input("Choose an option: ").lower()

        if choice == "1":
            display_available_courses(courses)
        elif choice == "2":
            selected = select_student(students)
            if selected is not None:
                current_student = selected
        elif choice == "3":
            search_courses(courses)
        elif choice == "4":
            register_course(current_student, courses)
        elif choice == "5":
            drop_course(current_student, courses)
        elif choice == "q":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Enter 1 to display courses or Q to quit.")


if __name__ == "__main__":
    main()

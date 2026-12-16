# part 2 - registration rules (tasks 4-7)
# works off alyssa's course/student dicts as is, nothing changed in her data

MAX_CREDITS = 13


# every id the user types goes thru this so " ece101" == "ECE101"
def clean_id(text):
    return text.strip().upper()


def find_course(courses, course_id):
    for course in courses:
        if course["id"] == course_id:
            return course
    return None


# credits arent stored on the student, just add up whatever they're registered for
def total_credits(student, courses):
    total = 0
    for course_id in student["registered"]:
        total += find_course(courses, course_id)["credits"]
    return total


# "1:00" -> minutes since midnight
# ponytail: data has no am/pm so 1-7 is treated as pm (1:00 = 13:00). breaks if a class ever starts before 8am
def to_minutes(time):
    hour, minute = time.split(":")
    hour = int(hour)
    if hour < 8:
        hour += 12
    return hour * 60 + int(minute)


# task 6 - true if two meeting strings overlap on any shared day
# meeting looks like "Mon/Wed 9:00-10:15"
def has_conflict(meeting_a, meeting_b):
    days_a, times_a = meeting_a.split()
    days_b, times_b = meeting_b.split()
    start_a, end_a = [to_minutes(t) for t in times_a.split("-")]
    start_b, end_b = [to_minutes(t) for t in times_b.split("-")]

    same_day = set(days_a.split("/")) & set(days_b.split("/"))
    # strict overlap, so back to back (end == start) is fine
    return bool(same_day) and start_a < end_b and start_b < end_a


# task 4 + 5
def register_course(student, courses):
    if student is None:
        print("Select a student first (option 2).")
        return

    course_id = clean_id(input("Enter course ID to register: "))
    course = find_course(courses, course_id)

    if course is None:
        print("Registration failed:", course_id, "does not exist.")
        return
    if course_id in student["registered"]:
        print("Registration failed: already registered for", course_id)
        return
    if course_id in student["completed"]:
        print("Registration failed: already completed", course_id)
        return

    # collect every problem so the student sees all of them at once
    problems = []

    if course["enrolled"] >= course["capacity"]:
        problems.append("course is full")

    new_total = total_credits(student, courses) + course["credits"]
    if new_total > MAX_CREDITS:
        problems.append("would bring you to " + str(new_total) + " credits (max is 13)")

    # task 5 - need ALL prereqs done
    missing = [p for p in course["prerequisites"] if p not in student["completed"]]
    if missing:
        problems.append("missing prerequisites: " + ", ".join(missing))

    for other_id in student["registered"]:
        other = find_course(courses, other_id)
        if has_conflict(course["meeting"], other["meeting"]):
            problems.append("time conflict with " + other_id + " (" + other["meeting"] + ")")

    if problems:
        print("Registration failed for", course_id + ":")
        for p in problems:
            print("  -", p)
        return

    student["registered"].append(course_id)
    course["enrolled"] += 1
    print("Registered", student["name"], "for", course_id)
    print("Total credits:", total_credits(student, courses), "| seats left in", course_id + ":", course["capacity"] - course["enrolled"])


# task 7
def drop_course(student, courses):
    if student is None:
        print("Select a student first (option 2).")
        return

    course_id = clean_id(input("Enter course ID to drop: "))
    if course_id not in student["registered"]:
        print("Drop failed: not registered for", course_id)
        return

    # just remove it, dont put it in completed
    student["registered"].remove(course_id)
    course = find_course(courses, course_id)
    course["enrolled"] -= 1
    print("Dropped", course_id, "for", student["name"])
    print("Total credits:", total_credits(student, courses), "| seats left in", course_id + ":", course["capacity"] - course["enrolled"])

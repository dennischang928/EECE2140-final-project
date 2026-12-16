# EECE2140 Final Project: Course Registration System

Menu-driven Python app for registering students in courses.

## Part 1: Alyssa (Courses & Students)

**Task 1: Display courses**
- [x] Course data: ID, name, credits, instructor, capacity, enrolled, meeting day/time, prereqs
- [x] Remaining seats = capacity - enrolled
- [x] Show courses as a table and mark the full ones

**Task 2: Students**
- [x] Student data: name, ID, year, completed courses, registered courses, total credits
- [x] Look up a student by ID and confirm they exist

**Task 3: Search & filter**
- [x] Search by ID or name (partial match, ignore case)
- [x] Filter: open seats, credits, meeting day

## Part 2: Dennis (Registration Rules)

**Task 4: Register**
- [x] Reject if the course doesn't exist
- [x] Reject if already registered or completed
- [x] Reject if the course is full
- [x] Reject if total credits > 13 (exactly 13 is allowed)
- [x] Reject if prereqs are missing (Task 5)
- [x] Reject on a time conflict (Task 6)
- [x] Print the reason for each rejection
- [x] On success, update the student (courses, credits) and the course (enrolled, seats)
- [x] Match IDs ignoring case and spaces

**Task 5: Prereqs**
- [x] Check that every prereq is completed (some courses have more than one)

**Task 6: Time conflicts**
- [x] Store each schedule as `{"day", "start", "end"}`
- [x] Convert times to minutes (don't compare strings)
- [x] Conflict only if same day and `startA < endB and startB < endA`

**Task 7: Drop**
- [x] Error if the student isn't registered for the course
- [x] Remove the course, subtract its credits, free the seat
- [x] Don't add it to completed courses
- [x] Print a confirmation

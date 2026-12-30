# Student Grade Calculator
# Beginner Python Project

print("=" * 45)
print("       STUDENT GRADE CALCULATOR")
print("=" * 45)

# Get student details
name = input("Enter student name: ")
roll_no = input("Enter roll number: ")

# Get marks for five subjects
subjects = ["Python", "Java", "C", "Mathematics", "Electronics"]

marks = []

print("\nEnter marks out of 100:")

for subject in subjects:
    while True:
        try:
            mark = float(input(f"Enter {subject} marks: "))

            if 0 <= mark <= 100:
                marks.append(mark)
                break
            else:
                print("Please enter marks between 0 and 100.")

        except ValueError:
            print("Invalid input! Please enter a number.")

# Calculate results
total = sum(marks)
percentage = total / len(subjects)

# Check pass or fail
if any(mark < 35 for mark in marks):
    result = "FAIL"
    grade = "F"
else:
    result = "PASS"

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "E"

# Display student report
print("\n" + "=" * 45)
print("            STUDENT RESULT")
print("=" * 45)

print("Student Name :", name)
print("Roll Number  :", roll_no)

print("\nSubject-wise Marks:")

for i in range(len(subjects)):
    print(f"{subjects[i]:15} : {marks[i]}")

print("-" * 45)
print("Total Marks  :", total, "/ 500")
print("Percentage   :", round(percentage, 2), "%")
print("Grade        :", grade)
print("Result       :", result)

print("=" * 45)
print("       THANK YOU!")
print("=" * 45)

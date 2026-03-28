#Assignment for (19/02/2026)
#Assignment Name: Student Data Manager

#Question:Store data for 5 students and print topper, average, grades.


#Description:Uses dictionary and loops.

students = {
    "A": 85,
    "B": 92,
    "C": 78,
    "D": 88,
    "E": 95
}

topper = max(students, key=students.get)
average = sum(students.values()) / len(students)

print("Topper:", topper)
print("Average:", average)

for name, marks in students.items():
    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    else:
        grade = "C"
    print(name, "Grade:", grade)
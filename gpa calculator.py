print("welecome to online GPA calculator")
print("plese enter all leter grades, one per line")
points= {
    "A+": 4.0, "A": 3.80, "A-": 3.67,
    "B+": 3.33, "B": 3.0, "B-": 2.67,
    "C+": 2.33, "C": 2.0, "C-": 1.67,
    "D+": 1.33, "D": 1.0, "F": 0.0
}
num_courses= 0
total_points = 0

while True:
    grade = input()
    if grade == "":
        break
    elif grade not in points:
        print(f" Unknown grade {grade} being ignored")
    else:
        num_courses += 1
        total_points += points[grade]

if num_courses>0:
    gpa= total_points/num_courses
    print(f"total GPA is {gpa: .3f}")
else:
    print("No valid grades entered..")




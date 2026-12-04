# Mission 3: School Result Sheet

student_count = int(input("Enter number of students: "))

if student_count <= 0:
    print("কোনো শিক্ষার্থী নেই")
else:
    total = 0
    highest = -1
    lowest = 101

    pass_count = 0
    fail_count = 0
    a_plus_count = 0

    highest_name = ""
    lowest_name = ""

    print("\n========== STUDENT RESULTS ==========")
    print(f"{'Name':<12} {'Marks':<8} {'Grade':<8} {'GPA':<8}")
    print("-------------------------------------")

    for i in range(student_count):
        name = input(f"\nEnter student {i + 1} name: ")
        marks = int(input("Enter marks: "))

        # Ask again until the marks are between 0 and 100.
        while marks < 0 or marks > 100:
            print("Marks must be between 0 and 100.")
            marks = int(input("Enter marks again: "))

        # Find the grade and GPA.
        if marks >= 80:
            grade = "A+"
            gpa = 5.00
        elif marks >= 70:
            grade = "A"
            gpa = 4.00
        elif marks >= 60:
            grade = "A-"
            gpa = 3.50
        elif marks >= 50:
            grade = "B"
            gpa = 3.00
        elif marks >= 40:
            grade = "C"
            gpa = 2.00
        elif marks >= 33:
            grade = "D"
            gpa = 1.00
        else:
            grade = "F"
            gpa = 0.00

        print(f"{name:<12} {marks:<8} {grade:<8} {gpa:<8.2f}")

        total += marks

        if marks >= 33:
            pass_count += 1
        else:
            fail_count += 1

        if marks >= 80:
            a_plus_count += 1

        if marks > highest:
            highest = marks
            highest_name = name

        if marks < lowest:
            lowest = marks
            lowest_name = name

    average = total / student_count

    print("\n========== CLASS SUMMARY ==========")
    print(f"Average Marks: {average:.2f}")
    print(f"Highest Marks: {highest}")
    print(f"Highest Scorer: {highest_name}")
    print(f"Lowest Marks: {lowest}")
    print(f"Lowest Scorer: {lowest_name}")
    print(f"Passed Students: {pass_count}")
    print(f"Failed Students: {fail_count}")
    print(f"A+ Students: {a_plus_count}")
    print("===================================")

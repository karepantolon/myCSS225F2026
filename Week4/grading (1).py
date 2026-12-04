# Calculating Grades (ok, let me think about this one)

# Write a program that will average 3 numeric exam grades, return an average test score, a corresponding letter grade, and a message stating whether the student is passing.

# Average	Grade
# 90+	A
# 80-89	B
# 70-79	C
# 60-69	D
# 0-59	F

# Exams: 89, 90, 90
# Average: 90
# Grade: A
# Student is passing.

# Exams: 50, 51, 0
# Average: 33
# Grade: F
# Student iis failing.

exam_one = int(input("Input exam grade one: "))

# FIX 1: There was one extra ) at the end of this line.
exam_two = int(input("Input exam grade two: "))

# FIX 2: Two problems. The variable was named exam_3 but used later
# as exam_three, and str() was wrong: we need int() to do math.
exam_three = int(input("Input exam grade three: "))

# FIX 3: List items must be separated by commas.
grades = [exam_one, exam_two, exam_three]

# FIX 4: "sum" is a built-in Python function. Naming a variable sum
# hides it, so use a different name such as total.
total = 0
# FIX 5: The loop must go through "grades" (the list), not "grade".
for grade in grades:
    total = total + grade

# FIX 6: Typo "grdes" -> grades. We also round the result because the
# sample output shows 89, 90, 90 (average 89.67) as 90, grade A.
avg = round(total / len(grades))

if avg >= 90:
    letter_grade = "A"
# FIX 7: This elif line was missing its colon.
elif avg >= 80 and avg < 90:
    letter_grade = "B"
# FIX 8: A quote mismatch ("C') broke this string. Also the old
# range (avg > 69) skipped exactly 70; it should be >= 70.
elif avg >= 70 and avg < 80:
    letter_grade = "C"
# FIX 9: D is 60-69 according to the table (the old code used 65).
elif avg >= 60 and avg < 70:
    letter_grade = "D"
# FIX 10: A bare "elif:" needs a condition. Everything below 60
# is an F, so use else:.
else:
    letter_grade = "F"

# FIX 11: Print the exams in the loop, but print the average and the
# grade only once. They were indented inside the loop, so they were
# repeated for every exam.
for grade in grades:
    print("Exam: " + str(grade))

print("Average: " + str(avg))

print("Grade: " + letter_grade)

# FIX 12: letter-grade (with a minus) is a subtraction, not a name.
# Use letter_grade. Also use == to compare strings, not "is".
if letter_grade == "F":
    # FIX 13: print needs parentheses in Python 3.
    print("Student is failing.")
else:
    print("Student is passing.")

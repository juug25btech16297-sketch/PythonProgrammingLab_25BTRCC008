stu_name = input("Enter the student name: ")
USN = input("Enter student usn: ")
maths_mark = int(input("Enter maths mark: "))
english_marks = int(input("Enter english marks: "))
science_marks = int(input("Enter science marks: "))
cs_marks = int(input("Enter Computer science marks: "))
social_science_marks = int(input("Enter social science marks: "))
total_marks = maths_mark + english_marks + science_marks + cs_marks + social_science_marks
percent = total_marks/5
average = total_marks/5
if percent >= 90:
    grade = "O"
elif percent >= 80:
    grade = "A+"
elif percent >= 70:
    grade = "A"
elif percent >= 60:
    grade = "B"
elif percent >=50:
    grade = "C"
else:
    grade = "RA"
print("Percent\t\tGrade")
print('''90 and above\tO
80-89\t\tA+
70-79\t\tA
60-69\t\tB
50-59\t\tC
Below 50\tRA''')
print(f"{percent}\t\t{grade}")

# REPORT CARD CENERATOR PROGRAM

print("### welcome to report card generator###\n")
all_subjects = ["Art","english","science","music","coding","i hate math !!!!!!!!!!!!!!! "]
report_cards=[]
num_students =int(input("Enter the number of students:"))

# collect student names and marks for each subject
for i in range(num_students):
    student_name = input(f"\n Enter name of student{i + 1}:")
    marks =[]
    print(f"Please provide {student_name}'s grades for the following subjects:")
    for subject in all_subjects:
        grade = int(input(f"{subject}:"))
        marks.append(grade)
    #Pack the name and marks together and add it to the report_cards list
    student_record=[student_name]+ marks
    report_cards.append(student_record)
# Display the final report cards for each student
print("\n----------------------------------------")
print("Congratulations to all students!")
print("Here are your final School report cards:")

#Display the report card with grades
print("\nReport Cards:")
for student in report_cards:
    print(f"\nStudent name:{student[0]}")
    for i in range (1, len(student)):
        print(f"{all_subjects[i-1]}:{student[i]}")
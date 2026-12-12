#08122026

def validate_user_input(user_input):
    if user_input.isdigit():
        return True
    else:
        return False


number_of_students_enrolled=input("Number of students enrolled: ")
key=validate_user_input(number_of_students_enrolled)
number_of_quizes_taken=input("Number of quizes taken: ")
key=validate_user_input(number_of_quizes_taken)

score_dictionary={}
score_list=[]
students_record=[]

if number_of_students_enrolled.isdigit() and number_of_quizes_taken.isdigit():
    number_of_students_enrolled=int(number_of_students_enrolled)
    number_of_quizes_taken=int(number_of_quizes_taken)
    for student in range(1, number_of_students_enrolled+1):
        score_list=[]
        print(f"------Student {student}------")
        for quiz in range(1, number_of_quizes_taken+1):
            score=input(f"Score for Quiz {quiz}: ")
            if score.isdigit():
                score=int(score)
                if 0<=score<=100:
                    score_list.append(score)
                else:
                    print(f"{score} is OUT OF RANGE!")
                    print("Score MUST be between 0 and 100!")
                    quit()
            else:
                print(f"{score} is not valid score!")
                quit()     
        students_record.insert(student, score_list)
else:
    print("Value(s) entered is/are not allowed!")
    quit()

quiz_average_list=[]
counter_one=0
counter_two=1
while counter_two<=number_of_quizes_taken:
    quiz_sum=0
    quiz_average=0.0
    for student_index in range(0, number_of_students_enrolled):
        for quiz_index_1 in range(counter_one, counter_two):
            quiz_sum+=students_record[student_index][quiz_index_1]
            quiz_average=f"{quiz_sum/number_of_students_enrolled:.2f}"
    quiz_average_list.append(quiz_average)
    counter_one+=1
    counter_two+=1

maximum_quiz_average = max(quiz_average_list)
maximum_quiz_number = quiz_average_list.index(maximum_quiz_average)
student_average_list=[]
for student_index in range(0, number_of_students_enrolled):
    student_total_score=0
    student_average_score=0.0
    count=0
    for quiz_index_2 in range(number_of_quizes_taken):
        student_total_score+=students_record[student_index][quiz_index_2]
        student_average_score=f"{student_total_score/number_of_quizes_taken:.2f}"
        count+=1
    student_average_list.append(student_average_score)
print("\n")

row_one= "STUDENT "
column = " "
row_one_column_last = "STUDENT AVG "
row_one_column_others = ""

print("=========== QUIZ GRADE REPORT ===========")
for count_quiz_one in range(1):
    for count_quiz in range(number_of_quizes_taken):
        row_one_column_others+=f"  QZ{count_quiz+1} "
print(f"{row_one}  {row_one_column_others}  {row_one_column_last}")

print("\n") 

for count_one in range(number_of_students_enrolled):
    row= " "
    for count_two in range(number_of_quizes_taken):
        row+= f" {students_record[count_one][count_two]:>3}  "

    print(f"STUDENT {count_one+1} {row}  {student_average_list[count_one]}", end="\n")

last_row= ""
for average in quiz_average_list:
    last_row+= f" {average:>3.5} "

print("\n")
print(f"QUIZ AVG {last_row}", end="\n")
print("===================***===================")
print(f"BEST QUIZ: QZ{maximum_quiz_number+1}  (AVERAGE {maximum_quiz_average})")










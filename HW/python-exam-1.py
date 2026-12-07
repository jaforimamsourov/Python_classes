# You are a developer at a school. The teacher gives you the marks of 4 students and asks you to build a small program that prepares the result.

students = { "Rahim": 78, "Salma": 92, "Karim": 35, "Nila": 64, "Sowrov" : 51 }

# 1.Print every student’s name and marks, one per line.
# Example: Rahim -> 78
for key,value in students.items():
    print(f"{key} : {value}")

# 2. Give each student a grade using this rule, and print it:
# 80 or more: A+
# 60 to 79: B
# 40 to 59: C
# below 40: Fail
for key, value in students.items():
    if value >=80:
        print("A+")
    elif value >= 60:
        print("B")
    elif value >= 40:
        print("C")
    else:
        print("Fail")

# 3.Calculate the total marks and the average marks of the class.
total_marks = 0
avarage_marks = 0
for key, value in students.items():
    total_marks += value
    avarage_marks = total_marks /(len(students))
print(f"Total Marks = {total_marks}\nAvarage Marks = {avarage_marks}")

# 4.Find the student who got the highest marks, and print the name.
highest_mark = 0
top_scorer = ""

for key,value in students.items():
    if value > highest_mark:
        highest_mark = value
        top_scorer = key
print(f"{top_scorer} you got highest marks in the class. Your marks : {highest_mark}")

# Another method :
top_scorer = max(students, key=students.get)
print(f"The topper of the class is : '{top_scorer}'")

# 5.Calculate the total marks and the average marks of the class.
Tota_marks = 0
Avarage_marks = 0
for key,value in students.items():
    Tota_marks += value
    Avarage_marks = Tota_marks /len(students)
print(f"Total Marks = {Tota_marks}\nAvarage Marks = {Avarage_marks}")

# 6.Find the student who got the highest marks, and print the name.
H_mark = 0
T_scorer = ""
for key,value in students.items():
    if value > H_mark:
        H_mark = value
        T_scorer = key
print(f"The top scorer = {T_scorer}, Mark = {H_mark}")

# 7.Make a list of only the students who passed (40 or more).
for key,value in students.items():
    if value >= 40:
        print(f"{key} : {value}")

# 8.Write a function get_grade(marks) that returns the grade, and use it in
def get_grade(marks):
    if marks >= 80:
        return "A+"
    elif marks >= 60:
        return "B"
    elif marks >= 40:
        return "C"
    else:
        return "Fail"
std1 = get_grade(87)
std2 = get_grade(57)
std3 = get_grade(37)
std4 = get_grade(78)
std5 = get_grade(82)
print(f"{std1}\n{std2}\n{std3}\n{std4}\n{std5}")
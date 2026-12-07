students = {
    "Rahim" : 78,
    "Salma" : 92,
    "Karim" : 35,
    "Nila" : 64
}
for key,value in students.items():
    print(f"{key}: {value}")

# 2. give each students a grade using this rule, and print it.

for key,value in students.items():
    if value >= 80:
        print(f"{key}: A+")
    elif value <=79 and value >=60:
        print(f"{key} : B")
    elif value <=59 and value >= 40:
        print(f"{key} : C")
    else:
        print(f"{key} : Fail")

# 3. total and avarage marks 
total = 0
count = 0
max_marks = 0

for key,value in students.items():
    total += value
    avarage = total/ (len(students))
    if max_marks < value :
        max_marks = value
print(f"Total = {total}, Avarage = {avarage}")
print(f"{key} got highest marks {max_marks}")
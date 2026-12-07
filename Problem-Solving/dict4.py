Employees = {
    "Rahim": 30000,
    "Karim": 45000,
    "Hasan": 25000,
    "Sowrov": 60000,
    "Jamal": 35000
}

# 1. যাদের salary ৩০,০০০ বা তার বেশি, তাদের salary ১০% বৃদ্ধি
Salary = 0
for key,value in Employees.items():
    if value >= 30000:
        Salary = ((value *10)/100)
        New_Salary = value + Salary
        Employees[key] = value + Salary
        print(New_Salary)
# 2. Updated dictionary print

Employees["Rahim"] = 33000
print(Employees)

# 3. সব employees-এর updated total salary

total = 0
for key,value in Employees.items():
    total += value
print("total Salary =",total)

# 4. Updated salary অনুযায়ী highest-paid employee
Highest_paid = 0
Employee_name = ""
for key,value in Employees.items():
    if value > Highest_paid:
        Highest_paid = value
        Employee_name = key
print("Highest Paid Employee : ", Employee_name)

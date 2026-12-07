Basic_salary = int(input("Enter your basic salary : "))
year_of_service = float(input("Enter your service year : "))
Salary = ""

if year_of_service >= 5:
    Salary = Basic_salary + ((Basic_salary * 20) / 100)
    if Salary >= 50000:
        Main_salary = Salary - ((Salary * 5)/100)
        print(f"Your Salary is = {Main_salary}")
    else :
        print(f" Your Salary is = {Salary}")
elif year_of_service >= 3 and year_of_service < 4:
    Salary = Basic_salary + ((Basic_salary * 10)/100)
    if Salary > 50000:
        Main_salary = Salary - ((Salary * 5)/100)
        print(f"Your Salary is = {Main_salary}")
    else :
        print(f"Your Salary is = {Salary}")
elif year_of_service > 1 and year_of_service > 2:
    Salary = Basic_salary + ((Basic_salary * 5)/100)
    if Salary >= 50000:
        Main_salary = Salary - ((Salary * 5)/100)
        print(f"Your Salary is = {Main_salary}")
    else:
        print(f"Your Salary is = {Salary}")
else:
    Salary = Basic_salary
    if Salary > 50000:
        Main_salary = Salary - ((Salary * 5)/100)
        print(f"Your Salary is = {Main_salary}")
    else:
        print(f"Your Salary is = {Salary}")
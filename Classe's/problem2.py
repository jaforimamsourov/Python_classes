"""একজন কর্মচারীর মাসিক basic salary = ৳30,000।

তার salary-এর উপর:

House Rent = Basic Salary-এর 20%
Medical Allowance = Basic Salary-এর 10%
Transport Allowance = ৳2,000
Tax = মোট salary-এর 5%
প্রশ্ন

Employee-এর শেষে হাতে পাওয়া salary (Net Salary) কত?"""


# Basic_Salary = 30000
# House_Rent = (Basic_Salary * 20) / 100
# Medical_Allowance = (Basic_Salary * 10) / 100
# Transport_Allowance = 2000
# Salary = Basic_Salary + (House_Rent + Medical_Allowance + Transport_Allowance)
# Tax = (Salary * 5) / 100

# Net_Salary = Salary - Tax

# print(Net_Salary)



"""তোমার কাছে user input-এর মাধ্যমে মোট টাকা নিতে হবে।

ধরো, একজন ব্যক্তির কাছে ৳1575 আছে।

সে এই টাকা 4 জনের মধ্যে সমানভাবে ভাগ করতে চায়।

তোমার program বের করবে:
প্রত্যেক ব্যক্তি কত টাকা পাবে
ভাগ করার পর কত টাকা বাকি থাকবে
যদি কোনো টাকা বাকি থাকে → Some money is remaining.
যদি কিছুই বাকি না থাকে → No money is remaining."""


Total_Money = int(input("Enter a Ammount : "))
Total_people =int(input("Enter how many peoples : "))

Each_gets = Total_Money // Total_people
Remaining = Total_Money % Total_people

if Remaining > 0 :
    print("The Extra money is = ", Remaining)
else:
    print("There is no extra.!")
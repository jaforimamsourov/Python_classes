#1. Use a while loop to print numbers from 10 down to 1 (countdown). When the loop ends, print "Blast off!".
# 
i = 10
# 
while i >= 1:
    print(i)
    i -= 1
print("Blast Off..!")
# 
# 2. Write a while loop that keeps asking the user to enter a secret word. The loop should only stop when the user types "python". Print "Access Granted" after they get it right.
# 
txt = input("Enter a secret Word : ")
Secret = "Python"
# 
while txt != Secret:
    txt = input("Try Again : ")
print("Access Granted..!")
# 
# 3. Write a function named calculate_bill(price, quantity) that multiplies price and quantity to find the total, adds a 5% tax to it, and returns the final amount. Call the function and print the result.
# 
def calculate_bill(price,quantity):
    Total = price * quantity
    vat = (Total * 5)/100
    Sub_total = Total + vat
    return Sub_total
# 
price = int(input("Enter unit price : "))
quantity = int(input("Enter quantity : "))
Total_bill = calculate_bill(price,quantity)
# Total_bill = calculate_bill(int(input("Enter unit price : ")), int(input("Enter quantity : ")))
print(f"Your final bill : {Total_bill}")
# 
# 4. Write a function named cube(n) that returns the cube of a number ($n \times n \times n$). Then write another function sum_of_cubes(a, b) that calls cube() for both numbers, adds their cubes together, and returns the result.
# 
def cube(n):
    return n * n * n
def sum_of_cubes(a,b):
    return cube(a) + cube (b)
a = int(input("Enter 1st number : "))
b = int(input("Enter 2nd number : "))
result = sum_of_cubes(a,b)
# 
print(result)
# 
# 5. Write a function named find_average(*numbers) that takes any number of values, calculates their average using a loop, and prints the average.
# 
def find_avarage(*numbers):
    if not numbers:
        print("No Numbers..!")
        return
# 
    Total = 0
    count = 0
# 
    for n in numbers:
        Total += n
        count += 1
# 
        avarage = Total / count
    print(f"Count = {count}, Total = {Total}")
    print(f"Avarage = {avarage}")
# 
find_avarage(1,2,3,4,5,6,7,8,9)
# 
# 6. Write a function named student_id(**details) that takes student details like name, roll, and section. Use a loop to print each key and its value formatted as:key : value
student_id = {
    "ID" : 1001,
    "name" : "Jafor",
    "Roll" : 1,
    "Class" : 8
}

def student_id1(**details):
    for key,value in details.items():
        print(f"{key} : {value}")


print(student_id)
student_id1(student_id)
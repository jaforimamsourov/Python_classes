# Problem 1
# Use a while loop to print numbers from 10 down to 1 (countdown). When the loop ends, print "Blast off!". in two methods (Using "range()" & operators)

# Operator ():
i = 10
while i >= 1:
    print(i)
    i -= 1
print("Blast Off!")

# Range ():
i = 10
while i in range(1,11):
    print(i)
    i -= 1
print("Blast off!")
# Problem 2
# Write a while loop that keeps asking the user to enter a secret word. The loop should only stop when the user types "python". Print "Access Granted" after they get it right.

secret = ""

while secret != "python":
    secret = input("Enter your secret word here : ")
    if secret == "python":
        print("Access Granted!")
    else:
        print("Wrong input try again..!")

# Problem 3

# Write a function named calculate_bill(price, quantity) that multiplies price and quantity to find the total, adds a 5% tax to it, and returns the final amount. Call the function and print the result.

def calculate_bill(price, quantity):
    
    Total = price * quantity
    Tax = Total * (5/100)
    Final_bill = Total + Tax
    print(f"Your final bill : {Final_bill}")
calculate_bill(int(input("Enter unit price : ")), int(input("Enter quantity : ")))

# Problem 4

# Write a function named cube(n) that returns the cube of a number ($n \times n \times n$). Then write another function sum_of_cubes(a, b) that calls cube() for both numbers, adds their cubes together, and returns the result.

def cube(n):
    return n ** 3

def sum_of_cube(a,b):
    result = cube(a) + cube(b)
    return result

print(sum_of_cube(2,5))



# Problem 5
# Write a function named find_average(*numbers) that takes any number of values, calculates their average using a loop, and prints the average.
# Example: find_average(10, 20, 30) should output 20.0.

def find_avarage(*numbers):
    Total = 0

    for num in numbers:
        Total += num
        print(f"Total = {Total}")

    avarage = Total /(len(numbers))
    print(f"The average = {avarage}")

find_avarage(10,50,40,31,64)
    

# Problem 6
# Write a function named student_id(**details) that takes student details like name, roll, and section. Use a loop to print each key and its value formatted as:key : value

def student_id(**details):
    for key,value in details.items():
        print(f"{key} : {value}")

student_id(name = "Jafor Imam", roll = 12, section = "A")

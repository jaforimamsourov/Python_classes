# # Problem 1 : Print the numbers from 1 to 15, each on a new line.

for i in range(1,16):
    print(i)

# Problem 2 : Take a number from the user and print its multiplication table (1 to 10).

number = int(input("Enter a number : "))

for num in range(1,11):
    print(number, "X", num, "=", number*num)


# Problem 3 : Calculate the sum of all numbers from 1 to 50 using a for loop.

Num = int(input("Enter a number : "))
Sum = 0
for num in range (1,Num+1):
    Sum += num
    print("Sum of Each : ", Sum)
print("Total Sum of numbers = ", Sum)
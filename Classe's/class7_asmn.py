# Problem 1 : Print the numbers from 1 to 15, each on a new line.

for i in range(1,16):
    print(i)

num = int(input("Enter a number : "))

# Problem 2 : Take a number from the user and print its multiplication table (1 to 10).

for i in range (1,11):
    print(num, "X", i, "=",(num*i))

# Problem 3 : Calculate the sum of all numbers from 1 to 50 using a for loop.

Number_of_Sum = 0
for i in range(1,51):
    Number_of_Sum += i
    print(Number_of_Sum)
print("Total Sum =", Number_of_Sum)

# Problem 4 : You have this list: [12, 7, 25, 40, 33, 18]
# Use a for loop to print only the even numbers, and also print how many even numbers there are.

List = [12, 7, 25, 40, 33, 18]

Total_Even = 0

for i in List:
    if i % 2 == 0:
        print(i)
        Total_Even = Total_Even + 1
print("Total Even = ", Total_Even)

# Problem 5 : Use this dictionary:
# marks = {"math": 80, "english": 65, "science": 90}
# Using a for loop, print each subject with its marks, then print the total and the average.

marks = {"math": 80, "english": 65, "science": 90}

for keys,value in marks.items():
    print(keys,value)
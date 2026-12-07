# Problem 1
# Print the numbers from 1 to 15, each on a new line.
for i in range(1,11):
    print(i)

# Problem 2
# Take a number from the user and print its multiplication table (1 to 10).
# Example: 5 x 1 = 5, 5 x 2 = 10 ...
num = int(input("Enter table number : "))
for i in range(1,11):
    Table = num * i
    print(f"{num} x {i} = {Table}")

# Problem 3
# Calculate the sum of all numbers from 1 to 50 using a for loop.
total = 0
for i in range(1,51):
    total += i
    print(i)
print(f"Sum of number = {total}")

# Problem 4
# You have this list: [12, 7, 25, 40, 33, 18]
# Use a for loop to print only the even numbers, and also print how many even numbers there are.
# "Even"

num_list = [12, 7, 25, 40, 33, 18]
even_count = 0
sum_even = 0
for num in num_list:
    if num % 2 == 0:
        print(num)
        sum_even += num
        even_count += 1
print(f"Total even number = {even_count}")
print(f"Total Sum of even = {sum_even}")

# "ODD"

odd_count = 0
sum_odd = 0
for num in num_list:
    if num % 2 != 0:
        print(num)
        sum_odd += num
        odd_count += 1
print(f"Total sum of ODD = {sum_odd}")
print(f"Count of ODD = {odd_count}")

# Problem 5
# Use this dictionary:
marks = {"math": 80, "english": 65, "science": 90}
# Using a for loop, print each subject with its marks, then print the total and the average.
total = 0
avarage = 0

for key,value in marks.items():
    print(f"{key} : {value}")
    total += value
    avarage = total / len(marks)
print(f"Total marks : {total}")
print(f"Avarage of marks : {avarage}")

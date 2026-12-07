# # 1. Number Counting
# # while loop ব্যবহার করে ১ থেকে ৫০ পর্যন্ত সংখ্যা print করো।
# i = 1
# while i <= 50:
#     print(i)
#     i += 1

# # Sum of Numbers
# # while loop ব্যবহার করে ১ থেকে ৫০ পর্যন্ত সব সংখ্যার যোগফল বের করো।

# i = 1
# total = 0
# while i <= 50:
#     total += i
#     i += 1
# print(f"Sbutoal = {total}")

# # 3. Multiplication Table
# # User-এর কাছ থেকে একটি সংখ্যা input নাও এবং সেই সংখ্যার multiplication table ১ থেকে ১০ পর্যন্ত print করো।

# User = int(input("Enter a number : "))
# i = 1

# while i <= 10:
#     Table = User * i
#     print (f"{User} * {i} = {Table}")
#     i += 1


# 1. Stop at 7

# একটি while loop ব্যবহার করে ১ থেকে ১০০ পর্যন্ত সংখ্যা print করো। কিন্তু যখন সংখ্যা ৭ হবে, তখন break ব্যবহার করে loop বন্ধ করবে।

# i = 1

# while i <= 100:
#     if i == 7:
#         break
#     print(i)
#     i += 1


# i = 0
# while i < 20:
#     i += 1
#     if i == 5:
#         continue
#     if i == 10:
#         continue

#     print(i)


# i = 0

# while i < 20:
#     i += 1
#     if i == 5:
#         continue
#     if i == 10:
#         continue
#     if i == 15:
#         break
#     print(i)

# num = int(input("Enter a number : "))
# i = 1
# factorial = 1
# while i <= num:
#     factorial *= i
#     i += 1
# print(factorial)


# Num = int(input("Enter a number : "))
# total = 0

# while Num > 0:
#     Digit = Num % 10
#     total += Digit
#     Num = Num // 10
# print(total)

# num = int(input("Enter a number : "))

# reverse = 0

# while num >0:
#     digit = num % 10
#     reverse = reverse * 10 + digit
#     num = num // 10
# print(reverse)

num = int(input("Enter number : "))
i = 1
Even = 0
Odd = 0

while i <= num :
    if i % 2 == 0:
        Even += 1
    else:
        Odd += 1
    i += 1
print(f"Even Count = {Even}")
print(f"Odd Count = {Odd}")
"""Topics Covered...! --->Indexing, Slicing, Step, Reverse, append(), insert(), remove(), pop(), sort(), sorted()"""


# Subjects = ["Math", "Physics", "Chemistry", "English", "Bangla"]
# print(Subjects)
# print(Subjects[0])
# print(Subjects[-1])
# Subjects[1] = "Biology"
# print(Subjects)
# Subjects.append("ICT")
# print(Subjects)

# Fruits = ["Apple", "Banana", "Mango", "Orange"]

# Fruits.append("Grapes")
# print(Fruits)
# Fruits.insert(2, "Watermelon")
# print(Fruits)
# Fruits.remove("Banana")
# print(Fruits)
# Fruits.pop(3)
# print(Fruits)
# Fruits.append("Pineapple")
# print(Fruits)

# Numbers = [10, 20, 30, 40, 50, 60, 70]
# # print(Numbers[:3])
# # print(Numbers[4:])
# # print(Numbers[1:4])
# # print(Numbers[3:6])
# # print(Numbers[3:4])
# print(Numbers[::2])
# print(Numbers[::3])
# Numbers.reverse()
# print(Numbers)
# Numbers[::-1]
# print(Numbers)
# print(Numbers[::2])



Numbers = [45, 12, 89, 23, 67, 34, 10]
Numbers.sort()
print(Numbers)
Numbers.sort(reverse=True)
print(Numbers)
New_Num = sorted(Numbers)
print(New_Num)
New_Num.reverse()
print(New_Num)
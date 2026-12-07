# Products = {
#     "Laptop": 60000,
#     "Mobile": 25000,
#     "Headphone": 2000,
#     "Keyboard": 1500,
#     "Monitor": 12000
# }

# # 1. সব product-এর মোট দাম

# Total = 0

# for key, value in Products.items():
#     Total = Total + value
#     print(Total)
# print("Total price = ", Total)

# # 2. সব product-এর average price

# Avg = 0

# for key,value in Products.items():
#     Avg = Total/len(Products)
# print("Avarage is = ", Avg)

# # 3. Average price-এর চেয়ে বেশি দামের product-গুলোর নাম

# max_products = ""

# for key,value in Products.items():
#     if value > Avg:
#         max_products = key
#         print("Max products : ", max_products)

Student = {
    "Zamil" : 72,
    "Karim" : 76,
    "Rahim" : 84,
    "Sowrov" : 37,
    "Abdullah" : 88,
    "Ashiq" : 33,
    "Amir" : 29
    }
# 1. সব student-এর marks
Marks = ""
for key,value in Student.items():
    Marks = value
    print(Marks)

# 2. মোট marks

Total = 0

for key,value in Student.items():
    Total += value
print("Total Value = ", Total)

# 3. Average marks

Avg = Total / len(Student)
print("Avarage Marks : ", Avg)

# 4. Highest marks পাওয়া student
Highest = 0
Student_name = ""
for key,value in Student.items():
    if Highest<value:
        Highest = value
        Student_name = key
print("Student Name = ",Student_name)

# 5. 40-এর নিচে marks পাওয়া student-দের নাম
for key,value in Student.items():
    if value<40:
        print(key)
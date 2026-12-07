# Employees = {
#     "Employee1": {
#         "Name": "Rahim",
#         "Age": 25,
#         "Salary": 30000
#     },

#     "Employee2": {
#         "Name": "Karim",
#         "Age": 30,
#         "Salary": 45000
#     },

#     "Employee3": {
#         "Name": "Hasan",
#         "Age": 28,
#         "Salary": 25000
#     }
# }


# print("Rohim_Salary : ", Employees["Employee1"]["Salary"])
# print("Karim_Age : ", Employees["Employee2"]["Age"])

# Employees["Employee3"]["Salary"] = 35000
# print("Hasan Salary : ", Employees["Employee3"]["Salary"])

# Employees["Employee4"] = {
#     "Name" : "Jamal",
#     "Age" : 32,
#     "Salary" : 40000
# }

# print(Employees["Employee4"])

# total = 0
# for key,value in Employees.items():
#     total_salary = value.get("Salary")
#     total += total_salary
# print("Total Salary : ",total)

# for key,value in Employees.items():
#     print(value["Name"], ":", value["Salary"])

Products = [
    {
        "Name": "Laptop",
        "Price": 60000,
        "Quantity": 2
    },
    {
        "Name": "Mobile",
        "Price": 25000,
        "Quantity": 3
    },
    {
        "Name": "Keyboard",
        "Price": 1500,
        "Quantity": 5
    }
]

# 1. Laptop-এর Price Print
print(Products[0] ["Price"])
# 2. Mobile-এর Quantity Print
print(Products[1]["Quantity"])
# 3. Keyboard-এর Price 1500 থেকে 2000 Update
Products[2]["Price"] = 2000
print(Products[2]["Price"])
# 4. নতুন Product যোগ করো: Monitor, Price 12000, Quantity 2
Products.append({
    "Name" : "Monitor",
    "Price" : 12000,
    "Quantity" : 2
})

print(Products[3])

# 5. সব Product-এর Price যোগ করে Total Price বের 

Total = 0

for product in Products:
    Total += product["Price"]
print("Total Price : ", Total)

# 6. Loop ব্যবহার করে সব Product-এর Name, Price এবং Quantity Print

for product in Products:
    print(product["Name"],product["Price"], product["Quantity"])

# 7. প্রতিটি Product-এর মোট Stock Value বের

Stock_Value = 0
Total_Stock_value = 0
for value in Products:
    Stock_Value = (value["Price"] * value["Quantity"])
    Total_Stock_value += Stock_Value
    print(value["Name"], "=", Stock_Value)
print("Total Stocks Value = ", Total_Stock_value)
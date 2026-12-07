# Laptop = {
#     "Brand": "HP",
#     "Price": 60000,
#     "RAM": "16GB",
#     "Storage": "512GB"
# }
# Laptop.update({"Price": 65000})
# print(Laptop)
# Laptop.update({"Processor": "Core i5"})
# print(Laptop)
# Laptop.pop("RAM")
# print(Laptop)
# print("Brand" in Laptop)
# print("Graphics" in Laptop)

# Products = {
#     "Laptop": 60000,
#     "Mobile": 25000,
#     "Headphone": 2000,
#     "Keyboard": 1500
# }

# for key in Products:
#     print(key)

# for values in Products.values():
#     print(values)
# for key, values in Products.items():
#     print(key, ":", values)
# Products.items()
# print(len(Products))

Products = {
    "Laptop": 60000,
    "Mobile": 25000,
    "Headphone": 2000,
    "Keyboard": 1500,
    "Monitor": 12000
}

# for key, values in Products.items():
#     print(key, ":", values)

# for key, values in Products.items():
#     if values > 10000:
#         print(key)
total = 0

for keys, value in Products.items():
    total = total + value
print(total)

# max_price = 0
# max_product = ""

# for key, value in Products.items():
#     if value < max_price:
#         max_price = value
#         max_product = key
# print(max_product, ":", max_price)

min_price = float("inf")
min_product = ""

for key, value in Products.items():
    if value < min_price:
        min_product = key
        min_price = value
print(min_product, ":", min_price)



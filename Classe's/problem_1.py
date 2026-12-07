# # Problem: Student Result Calculator

# # একজন student-এর name, age, এবং 3টি subject-এর marks user-এর কাছ থেকে input নিতে হবে।

# Std_name = input("Enter your name : ")
# age = int(input("Enter your age : "))
# Math = int(input("Enter your math marks : "))
# Physics = int(input("Enter your Physics marks : "))
# Chemistry = int(input("Enter your Chemistry marks : "))

# Average = (Math + Physics + Chemistry) / 3
# total = Math + Physics + Chemistry

# if Average >= 40:
#     print("You are Passed.")
# else:
#     print("You are Fail.")

# print(f"Student name : {Std_name} and age : {age}")
# print(f"Your total marks is {total} and average marks is {Average}")



""" একটি দোকানে একটি ব্যাগের দাম ৳1200।

দোকানদার ব্যাগটির উপর 15% discount দিল।

তারপর discount-এর পরের দামের উপর 5% VAT যোগ করা হলো।

👉 প্রশ্ন: শেষ পর্যন্ত ক্রেতাকে মোট কত টাকা দিতে হবে? """

# Main_price = 1200
# Discount = (1200 *15) / 100
# Vat = ((Main_price - Discount) * 5) / 100

# Payable = (Main_price - Discount) + Vat
# print(Payable)


""" একজন দোকানদার একটি মোবাইল ৳20,000 দিয়ে কিনলেন।

তিনি মোবাইলটি 20% লাভে বিক্রি করতে চাইলেন।

কিন্তু customer-কে আকৃষ্ট করার জন্য তিনি বিক্রয়মূল্যের উপর 10% discount দিলেন।

👉 প্রশ্ন: Discount দেওয়ার পর customer-কে শেষ পর্যন্ত কত টাকা দিতে হবে? """


Main_price = 20000
Profit = (Main_price * 20) / 100
Selling_price = Main_price + Profit
Discount = (Selling_price * 10) / 100

Final_price = Selling_price - Discount
print(Final_price)
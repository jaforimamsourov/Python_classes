"""এবার এমন একটা problem দেব যেখানে if/elif/else + % + // + arithmetic একসাথে লাগবে।

Problem: ATM টাকা ভাঙানো

User input দিয়ে একটি amount নেবে। যেমন:

Enter amount: 2875

Program-কে বের করতে হবে:

কয়টা 1000 টাকার নোট
কয়টা 500 টাকার নোট
কয়টা 100 টাকার নোট
কয়টা 50 টাকার নোট
শেষে কত টাকা remaining আছে

এবার নিজে চিন্তা করে solve করো। 😈"""

Amount = int(input("Enter your amount : ")) #2875

Thousand = Amount // 1000 
Five = (Amount % 1000) // 500 
Hundred = (Amount % 500) // 100 
Fifty = (Amount % 100) // 50 
Remaning = Amount % 50

if Thousand >= 1 :
    print(f"1000 Note = {Thousand}")
if Five >= 1:
    print(f"500 Notes = {Five}")
if Hundred >= 1:
    print(f"100 Nots = {Hundred}")
if Fifty >= 1:
    print(f"50 Notes = {Fifty}")
if Remaning >=1:
    print(f"Change is = {Remaning}")
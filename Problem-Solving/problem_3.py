"""
🏧 Problem: ATM Withdrawal System

একটা ATM program বানাও।

User input দিয়ে withdraw amount নেবে।

Rules
প্রথমে check করবে amount 100-এর গুণিতক কিনা।
না হলে → "Please enter amount in multiples of 100."
হলে → পরের ধাপে যাবে।
যদি amount 10,000-এর বেশি হয়:
"Maximum withdrawal limit is 10000."
যদি amount valid হয়, তাহলে note count বের করবে:
1000 টাকার note
500 টাকার note
100 টাকার note
এরপর যদি amount 5000 বা তার বেশি হয়:
"High amount withdrawal"
আর যদি 5000-এর কম হয়:
"Normal withdrawal"
"""
Max = 10000
Amount = int(input("Enter you amount : "))
if Amount % 100 != 0:
    print("Enter amount in multiples of 100.")
elif Amount > Max:
    print(f"Maximum limit of withdrawal limit is = {Max}")
else : 
    Thousand = Amount // 1000
    Remaning = Amount % 1000
    Five_hundred = Remaning // 500
    Remaning = Remaning % 500
    Hundred = Remaning // 100
    print(f"1000 Note = {Thousand}")
    print(f"500 Note = {Five_hundred}")
    print(f"100 Note = {Hundred}")

    if Amount > 5000:
        print("High amount reached..! Can't Withdraw.!")
    else:
        print("Withdraw Successful...!")

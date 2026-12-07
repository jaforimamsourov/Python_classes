"""Real-Life Electricity Bill Calculator।

এবার তোমাকে শুধু calculation না, decision making-ও করতে হবে।

⚡ Problem: Electricity Bill Calculator

একজন customer এক মাসে কত unit electricity ব্যবহার করেছে সেটা input() দিয়ে নাও।

📋 Rules

বিদ্যুৎ ব্যবহারের উপর bill হবে:

Units	প্রতি Unit-এর দাম
প্রথম 100 units	৳5
পরের 100 units	৳7
200-এর বেশি units	৳10

অর্থাৎ:

0-100 units → সব unit X ৳5
101-200 units → প্রথম 100 X ৳5 + বাকি X ৳7
200+ units → প্রথম 100 X ৳5 + পরের 100 X ৳7 + বাকি X ৳10
🎁 Extra Rule

Bill যদি ৳2000 বা তার বেশি হয়, তাহলে 5% surcharge যোগ হবে।

Bill যদি ৳2000-এর কম হয়, surcharge নেই।
"""
Unit_use = int(input("Enter electricity used unit : "))

if Unit_use <= 100:
    Bill = Unit_use * 5

elif Unit_use > 100 and Unit_use <= 200:
    first_100 = 100 * 5
    Remaning_unit = Unit_use - 100
    Bill = first_100 + (Remaning_unit * 7)

else :
    first_100 = 100 * 5
    next_100 = 100 * 7
    Remaning_unit = Unit_use - 200
    Bill = first_100 + next_100 + (Remaning_unit * 10) 

if Bill >= 2000:
    Survice_Charge = Bill * 5 / 100
else :
    Survice_Charge = 0
Total_Bill = Bill + Survice_Charge
print(f"Your Total Bill = {Total_Bill}")
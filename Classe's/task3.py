"""Task: Mobile Recharge Offer System

You will build a mobile recharge system. 
Based on the recharge amount entered by the user, the program should show the appropriate offer.

Take the recharge amount (tk) as input from the user. Then print the offer based on the following conditions:
If the amount is between →
If the amount is between →
If the amount is between →
If the amount is →
If the amount is →
"""
Recharge_amount = int(input("Enter your amount : "))

if Recharge_amount > 100 and Recharge_amount <= 150:
    option_1 = "4 GB 7 Days - 95 Taka"
    option_2 = "10 Minutes 7 Days - 98 Taka"
    option_3 = "200 Minutes 7 Days - 139 Taka"
    print(f"Available offers : 1. {option_1}\n 2. {option_2}\n 3. {option_3}")
elif Recharge_amount > 150 and Recharge_amount <= 300:
    option_1 = "12 GB + 120 Minutes 30 Days - 198 Taka"
    option_2 = "20 GB + 200 Minutes 30 Days - 298 Taka"
    option_3 = "15 GB 30 Days - 299 Taka"
    option_4 = "12 GB 7 Days - 169 Taka"
    print(f"Available offers : 1. {option_1}\n 2. {option_2}\n 3. {option_3}\n 4. {option_4}")
elif Recharge_amount > 300:
    option_1 = "25 GB + 300 Minutes 30 Days - 398 Taka"
    option_2 = "15 GB + 150 Minutes 30 Days - 318 Taka"
    option_3 = "35 GB + 450 Minutes 30 Days - 498 Taka"
    option_4 = "45 GB + 450 Minutes 90 Days - 998 Taka"
    option_5 = "For more - Choose : 111"
    print(f"Available offers : 1. {option_1}\n 2. {option_2}\n 3. {option_3}\n 4. {option_4}\n 5. {option_5}")
else:
    print("Vaag fokirnni taka nai abar offers dekhte asce.........!")
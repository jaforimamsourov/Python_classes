# Task: Mobile Recharge Offer System
# You will build a mobile recharge system. Based on the recharge amount entered by the user, the program should show the appropriate offer.
# Take the recharge amount (tk) as input from the user. Then print the offer based on the following conditions:
# If the amount is between →
# If the amount is between →
# If the amount is between →
# If the amount is →
# If the amount is →


Recharge_Amount = int(input("Enter your recharge amount : "))

package_1 = {
    "Minute" : "75 Minutes",
    "Data" : "10 GB",
    "Price" : "107 tk",
    "Expire Date" : "7 Days"
}

package_2 = {
    "Minute" : "175 Minutes",
    "Data" : "25 GB",
    "Price" : "499 tk",
    "Expire Date" : "15 Days"
}

package_3 = {
    "Minute" : "90 Minutes",
    "Data" : "15 GB",
    "Price" : "339 tk",
    "Expire Date" : "30 Days"
}

package_4 = {
    "Minute" : "00 Minutes",
    "Data" : "35 GB",
    "Price" : "350 tk",
    "Expire Date" : "30 Days"
}

package_5 = {
    "Minute" : "299 Minutes",
    "Data" : "00 GB",
    "Price" : "199 tk",
    "Expire Date" : "30 Days"
}

Three_days = {
    "Minute" : "10 Munites",
    "Data" : "1.5 GB",
    "Price" : "99 tk",
    "Expire Date" : "3 Days"
}


if Recharge_Amount > 50 and Recharge_Amount <= 100:
    print(f"Packages for you : \n 1. {Three_days}")
elif Recharge_Amount > 100 and Recharge_Amount <= 200:
    print(f"Packages for you : \n 1. {package_1}\n 2. {package_5}")
elif Recharge_Amount > 200 and Recharge_Amount <= 400:
    print(f"Packages for you : \n 1.{package_1}\n 2. {package_2}\n 3. {package_3}\n 4. {package_4} \n 5. {package_5}")
elif Recharge_Amount > 400 :
    print(f"Packages for you :\n 1. {package_1}\n 2. {package_2}\n 3. {package_3}\n 4. {package_4}\n 5. {package_5}")
else:
    print("There is no offer for you. Please rechage..!")
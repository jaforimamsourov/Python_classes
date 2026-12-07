"""You will build a restaurant bill calculator. 
Take the item's price and quantity as input from the user. 

Then calculate the total bill using the steps below:
Take the item price as input from the user
Take the quantity as input from the user
Calculate the subtotal (price X quantity)
Calculate VAT (5%) on the subtotal
Calculate Service Charge (10%) on the subtotal
Print the Total Bill (subtotal + VAT + service charge)"""

price = int(input("Enter item price : "))
Quantity = int(input("Enter item quantity : "))
vat = int(input("Enter Vat in percent : "))
service_charge = int(input("Enter Service Change in percent : "))
Total_price = price * Quantity
Vat = (Total_price * vat) / 100
Service_Charge = (Total_price * service_charge) / 100

Total_Bill = Total_price + Vat + Service_Charge
print("Your Bill = ", int(Total_Bill))

# print(f"Your total Bill is : Item price = {price} * {Quantity} + Vat = {Vat} + Service Charge = {Service_Charge}; Payable Bill = {Total_Bill}")
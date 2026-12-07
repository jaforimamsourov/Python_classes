# You will build a restaurant bill calculator. Take the item's price and quantity as input from the user. Then calculate the total bill using the steps below:
# Take the item price as input from the user
# Take the quantity as input from the user
# Calculate the subtotal (price × quantity)
# Calculate VAT (5%) on the subtotal
# Calculate Service Charge (10%) on the subtotal
# Print the Total Bill (subtotal + VAT + service charge)


price = int(input("Enter unit price : "))
quantity = int(input("Enter quantity : "))

sub_total = price * quantity
vat = sub_total * (5/100)
service_charge = sub_total * (10/100)

Total_Bill = sub_total + vat + service_charge

print(f"Your final bill = {Total_Bill}\n Bill Summery :\n | 1. Total product = {quantity}\n | 2. Cost per quantity = {price}\n | 3. vat (+5%) = {vat}\n | 4. Service Charge (+10%) = {service_charge}")
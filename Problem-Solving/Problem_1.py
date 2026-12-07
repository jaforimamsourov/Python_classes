"""একজন customer একটি দোকান থেকে ৩টি product কিনেছে।

তোমার program-এ user input দিয়ে নিতে হবে:

Product 1-এর দাম
Product 2-এর দাম
Product 3-এর দাম

তারপর:

তিনটি product-এর Total Price বের করবে।
যদি Total Price ৳5000 বা তার বেশি হয় → 10% discount
যদি Total Price ৳3000 বা তার বেশি কিন্তু ৳5000-এর কম হয় → 5% discount
যদি Total Price ৳3000-এর কম হয় → কোনো discount নেই
সবশেষে customer-এর Final Payable Amount দেখাবে।"""

product_1 = int(input("Enter the product price : ")) 
product_2 = int(input("Enter the product price : ")) 
product_3 = int(input("Enter the product price : "))

Total_price = product_1 + product_2 + product_3
Discount_1 = (Total_price * 10) / 100
Discount_2 = (Total_price * 5) /100

if Total_price >= 5000:
    price = Total_price - Discount_1
    print(f"Total price is : {Total_price}, You got 10% Discount = {Discount_1}. Your payable price is : {Total_price} - {Discount_1} = {price}")
elif Total_price >= 3000:
    price = Total_price -Discount_2
    print(f"Total price is : {Total_price}, You got 5% Discount = {Discount_2}. Your payable price is : {Total_price} - {Discount_2} = {price}")
else:
    print("No Discount! Please pay : ", Total_price)
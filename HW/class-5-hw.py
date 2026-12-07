my_cart = {
    "id" : 101,
    "items" : ["tomato", "meat", "egg"],
    "total_price" : 4500
}

# Requirements:
# 1. Print the cart id from my_cart
print(my_cart)
# 2. Print the items list
print(my_cart.items())
# 3. Print the first item and the last item from items (using indexing)
print("First item : ",my_cart["items"][0])
print("Last item : ", my_cart["items"][-1])
# 4. Print the first 2 items from items (using slicing)
First_2items = my_cart["items"][0:2]
print("Frist 2 items : ", First_2items)
# 5. Check if "egg" is in the cart. If yes, print "egg is in the cart", otherwise print "egg is not in the cart"
if "egg" in my_cart["items"]:
    print("Yes. Egg in the cart.")
else:
    print("No. Egg not in the cart.")
# 6. Add a new item "rice" to the cart (append)
my_cart["items"].append("rice")
print(my_cart["items"])
# 7. Remove "tomato" from the cart (remove)
my_cart["items"].remove("tomato")
print(my_cart["items"])
# 8. Print how many items are in the cart now (len)
print(len(my_cart["items"]))
# 9. Change total_price to 5000
my_cart["total_price"] = 5000
print(my_cart["total_price"])
# 10. Print the final my_cart
print(f"My Final my_cart = {my_cart}")
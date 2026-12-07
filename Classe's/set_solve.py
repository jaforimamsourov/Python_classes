# 1. Create a set colors = {"red", "blue", "green", "red", "blue"}. Print the set and its type.
# 2. Convert the list numbers = [1, 2, 2, 3, 3, 4] to a set. Print the result.
# 3. Create a set of 4 fruits. Print the set and its length (len).
# set_a = {"apple", "banana", "mango"}
# set_b = {"mango", "orange", "banana"}
# 4. Print the union of set_a and set_b.
# 5. Print the intersection (common items).
# 6. Print the difference (set_a set_b). -
# 7. Take the string "hello". Convert it to a set and print the unique characters.
# 8. Take the list ["a@gmail.com", "b@gmail.com", "a@gmail.com"]. Remove the duplicates and print how many unique emails there are.

# Submit Screenshot with code and output together.


Colors = {f"red, blue, green, red, blue"}
print(Colors)
print("Type of Colors: ", type(Colors))

Numbers = [1, 2, 2, 3, 3, 4]
Unique_number = set(Numbers)
print("Set Number: ", Unique_number)

Fruits = {"Apple", "Banana", "Orange", "Cherry"}
print("Lenght : ", len(Fruits))

set_a ={"Apple", "Banana", "Mango"}
set_b ={"Mango", "Orange", "Banana"}

a = set_a | set_b
print("Union Between Set_A & Set_B: ", a)
b = set_a & set_b
print("Intersection Between Set_A & Set_B: ", b)
c = set_a - set_b
print("Difference Between Set_A & Set_B:", c)

txt = "hello"
Unique_cr = set(txt)
print("Unique Characters: " ,Unique_cr)

Emails = ["a@gmail.com", "b@gmail.com", "a@gmail.com"]
New_Emails = set(Emails)
print("The Unique Emails Are: ", New_Emails)
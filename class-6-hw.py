# 1. Create a set colors = {"red", "blue", "green", "red", "blue"}. Print the set and its type.
colors = {"red", "blue", "green", "red", "blue"}
print(colors)
print(type(colors))
# 2. Convert the list numbers = [1, 2, 2, 3, 3, 4] to a set. Print the result.
numbers = [1, 2, 2, 3, 3, 4]
Set_number = set(numbers)
print(Set_number)
# 3. Create a set of 4 fruits. Print the set and its length (len).
fruits = {"Mango", "Orange", "Watermelon", "Guava"}
print(len(fruits))
set_a = {"apple", "banana", "mango"}
set_b = {"mango", "orange", "banana"}
# 4. Print the union of set_a and set_b. within two methods -> "union & |"
a_b = set_a.union(set_b)
print(a_b)
ab = set_a | set_b
print(ab)
# 5. Print the intersection (common items). within two methods -> "intersection and &"
print(set_a.intersection(set_b))
print(set_a & set_b)

# 6. Print the difference (set_a - set_b).
print(set_a.difference(set_b))
print(set_a - set_b)
# 7. Take the string "hello". Convert it to a set and print the unique characters.
Hello = "hello"
print(set(Hello))
# 8. Take the list ["a@gmail.com", "b@gmail.com", "a@gmail.com"]. Remove the duplicates and print how many unique emails there are.
Mail = ["a@gmail.com", "b@gmail.com", "a@gmail.com"]
print(set(Mail))
print(len(set(Mail)))
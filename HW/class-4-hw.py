# Task 1: List Practice
# Create a list with at least 5 items (your choice — numbers, names, anything).
List = ["Jafor Imam", 25, "Learner", "Programmer", "Foodie"]
# Using this list, do the following:
# Print the first and last item using indexing

List = ["Jafor Imam", 25, "Learner", "Programmer", "Foodie"]

print(f"First item : {List[0]}")
print(f"Last item : {List[-1]}")

# Slice the list to get the middle items
print(f"Middle items : {List[1:4]}")
print(f"Middle item = {List[2]}")

# Append a new item to the list
List.append("Python")
print(f"New List : {List}")
# Remove one item from the list
# List.remove(25)
List.pop(1)
print(List)
# Sort the list and print it
List.sort()
print(List)
List.sort(reverse=True)
print(List)

# Task 2: List to Tuple
List = ["Jafor Imam", 25, "Learner", "Programmer", "Foodie"]
# Take the same list from Task 1, convert it into a tuple using tuple().
Tuple = tuple(List)
# Print the tuple
print(Tuple)
# Try changing one value in the tuple (see what error you get)
# Tuple[1] = "Jafor"
# Access the first and last item of the tuple using indexing
print(f"First_item : {Tuple[0]}")
print(f"Last_item : {Tuple[-1]}")
# Task 3: Write in Your Own Words
"""Python Tuple are immuteable | It's means the tuple can't be changed | A tuple can be access able by indexing like list.
The biggest difference between list & tuple are : List is muteable | Tuple immuteable."""
# Write a short description (3-4 lines) explaining the difference between List and Tuple — what makes them different and when you would use one over the other.
"""List change kora jay, mane item add, remove ba modify kora jay. Tuple create korar por change kora jay na. Jokhon data change korte hobe tokhon List use korbo, ar data fixed rakhte chaile Tuple use korbo. List uses [] and Tuple uses ()."""
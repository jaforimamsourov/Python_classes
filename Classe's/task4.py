# Task 1: List Practice

"""
Create a list with at least 5 items (your choice — numbers, names, anything).
Using this list, do the following:
Print the first and last item using indexing
Slice the list to get the middle items
Append a new item to the list
Remove one item from the list
Sort the list and print it
"""

List = [10, "Sowrov", "Alu", True]

List2 = [1,6,0,3,8,2,11,9]


print(List[0], "\n",List[-1])
print(List[1:3])

List.append("Trying..")
print(List)
List.remove(10)
print(List)
List2.sort()
print(List2)

# Task 2: List to Tuple
"""
Take the same list from Task 1, convert it into a tuple using tuple().
Print the tuple
Try changing one value in the tuple (see what error you get)
Access the first and last item of the tuple using indexing
"""

Tuple = tuple(List)
print(Tuple)
print(type(Tuple))
print(Tuple[0:-1])

# Task 3: Write in Your Own Words
"""Write a short description (3-4 lines) explaining the difference between List and Tuple — what makes them different and when you would use one over the other."""


print(f"1. List : A list are mutable. Can add or remove in the list. A list also can be sorted by numbers, strings. \n 2. Tuple : Tuples are immutable. The Tuples are fixed can't be add or change able any data from tuples.")
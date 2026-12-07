# a = {1,3,4,6}
# b = {2,3,4,5}
# print(a & b) #Intersection

# fruit1 = {"Mango", "Banana", "Cherry"}
# fruit2 = {"Apple", "orange", "Mango"}

# print(fruit1 | fruit2) #Union

# print(fruit1-fruit2) #difference

# print(fruit1 ^ fruit2) #Symmetric



numbers = {10, 20, 20, 40, 10}
print(numbers)
print(len(numbers))
# print(numbers.add(50))
numbers.add(50)
print(numbers)
# print(numbers.remove(20))
numbers.remove(20)
print(numbers)
# print(numbers(30))
print(30 in numbers)
numbers2 = {30, 40, 50, 60}
print(numbers & numbers2)
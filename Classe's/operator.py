# Arithmetic operator (+, -, *, /, //, **, %)

num_1 = int(input("Enter number_1: "))
num_2 = int(input("Enter number_2: "))

Addition = num_1 + num_2
Subtraction = num_1 - num_2
Multification = num_1 * num_2
Exponentiation = num_1 ** num_2
Divition = num_1 / num_2
Floor_div = num_1 // num_2
Modulus = num_1 % num_2

final_result = (f"{Addition},{Subtraction}, {Multification}, {Exponentiation}, {Divition}, {Floor_div}, {Modulus}")

print(final_result)
num = 1
count = 0
while num <= 100:
    if num % 2 == 0:
        print(num)
        count += num
    num += 1
print("Total Count : ", count)
Amount =int(input("Enter withdraw amount : "))
if Amount % 100 != 0:
    print("Ivalid entry..!")

elif Amount >= 5000 and Amount < 10000:
    print("Large Withdraw Amount..!")
elif Amount > 10000:
    print("Maximum Withdraw Amount is 10,000")
else:
    Thousand = Amount // 1000
    Remain = Amount % 1000
    Five_hundred = Remain // 500
    Five_hundred_remain = Remain % 500
    Hundred = Five_hundred_remain // 100
    print(f"1000 notes = {Thousand}, 500 notes = {Five_hundred}, 100 notes = {Hundred}")
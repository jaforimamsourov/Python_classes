Bank = int(input("Enter bank amount : "))
Cash = int(input("Enter your cash amount : "))

if Bank >= 10000 and Cash >= 500:
    print("You can buy a new keyboard..!")
else:
    print("You can buy mouse..!")

if Bank >= 10000 or Cash >= 500:
    print("You can buy keyboard..!")
else:
    print("You can buy Mouse...!")


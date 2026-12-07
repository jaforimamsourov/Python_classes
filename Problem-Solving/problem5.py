"""একটি mobile operator-এর data package-এর usage অনুযায়ী bill:
| Data Usage    | প্রতি GB দাম |
| ------------- | -----------: |
| প্রথম 5 GB    |          ৳50 |
| পরের 5 GB     |          ৳40 |
| 10 GB-এর বেশি |          ৳30 |"""

Data_use = int(input("Enter Total Data Uses : "))

if Data_use <= 5:
    Bill = Data_use * 50

elif Data_use > 5 and Data_use <= 10:
    first_5GB = 5 * 50
    Remaning = Data_use - 5
    Bill = first_5GB + (Remaning * 40)

else:
    first_5GB = 5 * 50
    next_5GB = 5 * 40
    Remaning = Data_use - 10
    Bill = first_5GB + next_5GB + (Remaning * 30)
if Bill >= 500:
    Service_Charge = (Bill * 10) / 100
else:
    Service_Charge = 0
Total_Bill = Bill + Service_Charge
print(Total_Bill)
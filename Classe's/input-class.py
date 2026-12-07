name = input("Enter your name : ")
marks = int(input("Enter your marks : "))

if marks >= 85:
    print(f"Congratulations {name}. \n You got GPA 5")
elif marks < 85 and marks >= 75:
    print(f"Hey {name} good effort. Your result = A")
elif marks < 75 and marks >= 60 :
    print(f"Hey {name} need more effort to push. Your result = A-")
elif marks < 60 and marks >= 55:
    print(f"Not good effort. Your result = B")
elif marks < 55 and marks >=45:
    print(f"You have need to too much effort. Your result = C")
elif marks < 45 and marks >= 35:
    print(f"Oooops..! Your just passed. Your result = D")
else:
    print("You are failed...!")
# 1. Create a Student class with name and marks (use a constructor). Add a method show() that prints the name and “Pass” if marks are 40 or more, otherwise “Fail”. Create 3 students and call show() on each.

class Student():
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def show(self):

        if self.marks >= 40:
            print(f"Name : {self.name}, You are Passed with {self.marks}")
        else:
            Marks = (40 - self.marks)
            print(f"Name : {self.name}, You failed. Your Marks is {self.marks}")
            print(f"{self.name} you need more {Marks} to pass.!")

Student_1 = Student("Rahim", 78)
Student_2 = Student("Korim", 24)
Student_3 = Student("Masud", 41)

Student_1.show()
Student_2.show()
Student_3.show()

# 2. Create a Rectangle class with length and width. Add two methods: area() and perimeter(). Create 2 rectangles and print both values for each.

class Rectangle():
    def __init__(self, lenght, width):
        self.lenght = lenght
        self.width = width

    def Area(self):
        return (self.lenght * self.width)
    def Perimeter(self):
        return (2*(self.lenght + self.width))

r1 = Rectangle(3, 7)
r2 = Rectangle(9, 6)

print(f"Rectangle_1 : Area = {r1.Area()}, Paremeter = {r1.Perimeter()}")
print(f"Rectangle_2 : Area = {r2.Area()}, Paremeter = {r2.Perimeter()}")
    
    
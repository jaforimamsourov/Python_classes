# 1.Create a Student class with name and marks (use a constructor). Add a method show() that prints the name and “Pass” if marks are 40 or more, otherwise “Fail”. Create 3 students and call show() on each.
class Student():
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def show(self):
        if self.marks >= 40:
            print("Pass")
        else:
            print("Fail")
std1 = Student("Jafor", 92)
std2 = Student("Imam", 32)
std3 = Student("Sowrov", 52)
Student.show(std1)
Student.show(std2)
Student.show(std3)

# 2.Create a Rectangle class with length and width. Add two methods: area() and perimeter(). Create 2 rectangles and print both values for each.
class Rectangle():
    def __init__(self,length,width):
        self.length = length
        self.width = width
    def area(self):
        Area = self.length * self.width
        return Area
    def perimeter(self):
        Perimeter = 2 * (self.length + self.width)
        return Perimeter

Rectangle1 = Rectangle(int(input("Enter Area - 1 : ")), int(input("Enter Perimeter - 1 : ")))
Rectangle2 = Rectangle(int(input("Enter Area - 2 : ")), int(input("Enter Perimeter - 2 : ")))

print(f"Rectangle-1 =\nArea : {Rectangle1.area()}\nPerimeter : {Rectangle1.perimeter()}")
print(f"Rectangle-2 =\nArea : {Rectangle2.area()}\nPerimeter : {Rectangle2.perimeter()}")
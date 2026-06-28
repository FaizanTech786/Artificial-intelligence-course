import math

#Base class
class Shape:
            def area(self):
                pass

class Rectangle(Shape):
            def __init__(self, length, width):
                self.length = length
                self.width = width

            def area(self):
                return self.length * self.width
class Circle(Shape):
            def __init__(self, radius):
                self.radius = radius

            def area(self):
                return math.pi * self.radius * self.radius


        # Taking input
length = float(input("Enter length of rectangle: "))
        
width = float(input("Enter width of rectangle: "))
radius = float(input("Enter radius of circle: "))

        # Creating objects
rect = Rectangle(length, width)
circ = Circle(radius)

        # Printing areas
print("Area of Rectangle:", rect.area())
print("Area of Circle:", circ.area())
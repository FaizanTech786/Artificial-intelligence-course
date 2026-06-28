# # Create class
# class Student:

#     # Constructor
#     def __init__(self, marks):
#         self.marks = marks

#     # Method to get marks
#     def get_marks(self):
#         return self.marks


# # Create object and pass marks
# s1 = Student(85)

# # Call method and print value
# print(s1.get_marks())

class Animal:
    def eating(self):
        print("Animal is eating")

class Dogs(Animal):
    def bark(self):
        print("Dog is barking")

d = Dogs()
d.eating()
d.bark()
    
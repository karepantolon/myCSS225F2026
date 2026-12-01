'''
# Problem1
# Aman Osmonov
# 11/03/2026
# Problem 1: Function areaOfCircle(r) that returns the area of a circle using the math module

import math

def areaOfCircle(r):
    area = math.pi * r * r
    return area

# Call the function and print the result
radius = 5
print('The area of a circle with radius', radius, 'is', areaOfCircle(radius))
'''

'''
# Problem2
# Aman Osmonov
# 11/03/2026
# Problem 2: Function that checks whether a number is in range(1, 10)

def checkRange(number):
    if number in range(1, 10):
        print(number, 'is in the range')
    else:
        print(number, 'is not in the range')

# Call the function with two test numbers
checkRange(5)
checkRange(15)
'''

'''
# Problem3
# Aman Osmonov
# 11/03/2026
# Problem 3: Function that multiplies all the numbers in a list

def multiplyList(numbers):
    result = 1
    for n in numbers:
        result = result * n
    return result

# Use the list from the assignment
myList = [5, 2, 7, -1]
print('The product of the list is', multiplyList(myList))
'''

'''
# Problem4
# Aman Osmonov
# 11/03/2026
# Problem 4: Function that returns a new list with the unique elements of a list

def uniqueList(numbers):
    newList = []
    for n in numbers:
        # Only add the number if it is not already in the new list
        if n not in newList:
            newList.append(n)
    return newList

# Use the list from the assignment
myList = [1, 3, 3, 3, 6, 2, 3, 5]
print('Original list:', myList)
print('Unique list:', uniqueList(myList))
'''

'''
# Problem5
# Aman Osmonov
# 11/03/2026
# Problem 5: Use the drawSquare function to draw squares with turtle

import turtle

def drawSquare(t, sz):
    """Get turtle t to draw a square of sz side"""
    for i in range(4):
        t.forward(sz)
        t.left(90)

wn = turtle.Screen()

alex = turtle.Turtle()
alex.color("blue")

# Draw 12 squares, turning a little after each one to make a pattern
for i in range(12):
    drawSquare(alex, 100)
    alex.left(30)

wn.exitonclick()
'''

'''
# Problem6
# Aman Osmonov
# 11/03/2026
# Problem 6: Class car with added attributes 'type' and 'manufacturer'

# Difference between an attribute and a method:
# An attribute is a variable that belongs to an object and stores data
# (for example self.model, self.year, self.color).
# A method is a function defined inside a class that does something
# with the object (for example get_model() or fullspecs()).

class car:
    def __init__(self, model, year, color, type, manufacturer):
        self.model = model
        self.year = year
        self.color = color
        self.type = type
        self.manufacturer = manufacturer

    def get_model(self):
        return self.model

    def get_year(self):
        return self.year

    def get_color(self):
        return self.color

    # New methods for the new attributes
    def get_type(self):
        return self.type

    def get_manufacturer(self):
        return self.manufacturer

    # Updated to include type and manufacturer
    def fullspecs(self):
        return self.model + ' ' + str(self.year) + ' ' + self.color + ' ' + self.type + ' ' + self.manufacturer

car1 = car("Sports", 2012, "Blue", "Coupe", "Ford")
car2 = car("Sedan", 2020, "Black", "Four-door", "Toyota")

print(car1.get_color())
print(car1.get_model())
print(car2.get_color())
print(car1.get_type())
print(car2.get_manufacturer())
print(car1.fullspecs())
print(car2.fullspecs())
'''
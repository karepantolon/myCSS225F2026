'''''
# Problem 1: Use a for statement and random.randrange to print 10 random integers
# between 25 and 35
import random

for i in range(10):
    print(random.randrange(25, 36))
    
'''''
'''''
# Problem 2: Use random.randrange to print an odd integer between 0 and 100.
import random

number = random.randrange(1, 100, 2)
print(number)
'''''
'''''
# Problem 3
import random

days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
print(random.choice(days))
'''''
'''''
# Problem 4: Search on the internet for a way to calculate an approximation for pi. There are
# many that use simple arithmetic. Write a program to compute the approximation and then
# print that value as well as the value of math.pi from the math module.
import math

pi = 4 * (1 - 1/3 + 1/5 - 1/7 + 1/9 - 1/11 + 1/13 - 1/15 + 1/17 - 1/19)
print('My approximation of pi:', pi)
print('Math module pi:', math.pi)
'''''
'''''
# Problem 5
import math

radians = float(input('Enter a value in radians: '))
degrees = radians * (180 / math.pi)
print('My conversion:', degrees)
print('Math module conversion:', math.degrees(radians))
'''''
'''''
# Problem 6
import math

number = int(input('Enter a number to calculate its factorial: '))
result = 1
for i in range(1, number + 1):
    result = result * i
print('My factorial:', result)
print('Math module factorial:', math.factorial(number))
'''''
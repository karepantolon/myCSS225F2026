# Author: Aman Osmonov
# Date: December 4, 2026
# Problem 3
# Description: Collects numbers from the user until the total is over 100.

numbers = []   # every number the user enters
total = 0      # running total of the numbers

# The while condition is checked before each pass. Because the total
# is updated at the end of every pass, the check always sees the sum
# AFTER the latest number was added. The loop keeps going while the
# total is 100 or less and stops as soon as it is over 100.
while total <= 100:
    number = int(input("Enter a number: "))
    numbers.append(number)       # save the number in the list
    total = total + number       # update the running total

print("Numbers entered:", numbers)
print("Total:", total)

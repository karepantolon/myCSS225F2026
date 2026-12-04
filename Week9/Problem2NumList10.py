# Author: Aman Osmonov
# Date: December 4, 2026
# Problem 2
# Description: Uses a while loop to build the list [0, 1, ..., 10].

L = []        # empty list that will hold the numbers
counter = 0   # counter starts at 0

# <= 10 is used (not < 10) so that 10 is included in the list
while counter <= 10:
    L.append(counter)   # add the current number to the list
    counter = counter + 1   # move to the next number

print(L)

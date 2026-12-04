# Author: Aman Osmonov
# Date: December 4, 2026
# Problem 4
# Description: Finds the multiples of 10 below 50 using a while loop.

counter = 0   # counter starts at 0
tens = []     # empty list for the multiples of 10

# "Until the counter reaches 50" means the loop stops when the counter
# gets to 50, so 50 itself is not processed. That is why the condition
# is counter < 50 (not <= 50), and the result is [0, 10, 20, 30, 40].
while counter < 50:
    if counter % 10 == 0:    # divisible by 10?
        tens.append(counter)
    counter = counter + 1    # always move forward, or the loop never ends

print(tens)

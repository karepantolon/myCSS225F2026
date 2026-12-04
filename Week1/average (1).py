#!/usr/bin/env python
# Author: Aman Osmonov
# Last edited: December 4, 2026
# This program asks for the scores of three game rounds and
# calculates and displays their average.

# Ask for each round score and store it as an integer
round1 = int(input("Enter score for round 1: "))
round2 = int(input("Enter score for round 2: "))
round3 = int(input("Enter score for round 3: "))

# Add the three scores and divide by 3 to get the average
average = (round1 + round2 + round3) / 3

# Display the calculated average score
print ("the average score is: ", average)

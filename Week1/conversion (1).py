#!/usr/bin/env python
# Author: Aman Osmonov
# Last edited: December 4, 2026
# This program converts a speed entered in kilometers per hour
# (km/h) to miles per hour (mph) and displays both values.

# Ask the user for a speed in km/h and store it as an integer
kmh = int(input("Enter km/h: "))

# Convert to mph (1 km/h is about 0.6214 mph)
mph =  0.6214 * kmh

# Show the original km/h speed next to the converted mph value
print("Speed:", kmh, "KM/H = ", mph, "MPH")

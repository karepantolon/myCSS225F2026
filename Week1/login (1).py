#!/usr/bin/env python
# Author: Aman Osmonov
# Last edited: December 4, 2026
# This program asks for a username and checks it against two
# known users. It prints a different message for each known
# user and denies access to anyone else.

# Ask the user to type their username
username = input("Login: >> ")

# The two usernames that are allowed to log in
user1 = "Jack"
user2 = "Jill"

# Check the entered name against each allowed user in turn
if username == user1:
    print("Access granted")
elif username == user2:
    print("Welcome to the system")
else:
    # The name did not match either allowed user
    print("Access denied")

# A time traveler has suddenly appeared in your classroom!

# Create a variable representing the traveler's
# year of origin (e.g., year = 2000)
# and greet our strange visitor with a different message
# if he is from the distant past (before 1900),
# the present era (1900-2020) or from the far future (beyond 2020).

# FIX 1: Assignment uses one = (two == means "compare").
# FIX 2: The function is int(input(...)), not int.input(...).
# FIX 3: The string started with " but ended with ', so the quotes
# did not match. Use the same quote at both ends.
year = int(input("Greetings! What is your year of origin? "))

# FIX 4: Boundaries. The instructions say 1900-2020 is the present,
# so 1900 and 2020 both count as present. Past means strictly
# before 1900, and future means strictly after 2020.
# FIX 5: if/elif/else lines must end with a colon.
if year < 1900:
    # FIX 6: The apostrophe in "that's" ended the single-quoted
    # string early. Use double quotes around text that has an '.
    print("Woah, that's the past!")
# FIX 7: Python uses "and", not "&&". A chained comparison works too.
elif year >= 1900 and year <= 2020:
    print("That's totally the present!")
# FIX 8: A bare "elif:" needs a condition. This is the last case
# (everything left over), so it should be else:.
else:
    print("Far out, that's the future!!")

# FIX 1: Use one naming style (snake_case) everywhere. The old code
# created currentTimeStr but later used current_time_str, which
# does not exist, so Python raised a NameError.
current_time_str = input("What is the current time (in hours 0-23)? ")
# FIX 2: The input( call was missing its closing parenthesis.
wait_time_str = input("How many hours do you want to wait? ")

current_time_int = int(current_time_str)
wait_time_int = int(wait_time_str)

# FIX 3: Clock time wraps after 24 hours, so use % 24 (remainder).
# Example: 23 + 5 = 28, and 28 % 24 = 4.
final_time_int = (current_time_int + wait_time_int) % 24
# FIX 4: The old code printed finalTime_Int, a name that was never
# defined. The name must match the one assigned above.
print(final_time_int)

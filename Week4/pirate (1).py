# FIX 1: The prompt string was missing its closing quote.
greeting = input("Hello, possible pirate! What's the password? ")
# FIX 2: The list was opened with [ but closed with ), and the
# if line had no colon. A list must close with ].
if greeting in ["Arrr!"]:
    print("Go away, pirate.")
# FIX 3: A bare "elif" needs a condition and a colon. Here we want
# "everything else", so we use else: instead.
else:
    # FIX 4: The print must be indented inside the else block.
    print("Greetings, hater of pirates!")

# Create a collection of these authors and
# the year they kicked the bucket;
# print the collection in the following format:

# Charles Dickens died in 1870.

# Charles Dickens, 1870
# William Thackeray, 1863
# Anthony Trollope, 1882
# Gerard Manley Hopkins, 1889

# FIX 1: The name was misspelled "authrs", but the loop used
# "authors". The dictionary name must be spelled the same way
# everywhere.
# FIX 2: The dictionary was never closed. It needs a closing }
# after the last entry.
authors = {
    "Charles Dickens": "1870",
    "William Thackeray": "1863",
    "Anthony Trollope": "1882",
    "Gerard Manley Hopkins": "1889"
}

# FIX 3: A for loop needs a colon at the end of its first line.
# FIX 4: .items() uses parentheses (), not braces {}, and the two
# loop variables must be separated by a comma: author, date.
for author, date in authors.items():
    # FIX 5: Old style formatting was wrong ("%d" does not work on
    # a string, and the whole dictionary was printed instead of one
    # author). An f-string is cleaner. Parentheses are required
    # around print's arguments in Python 3.
    print(f"{author} died in {date}.")

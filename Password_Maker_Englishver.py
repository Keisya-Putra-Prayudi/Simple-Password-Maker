# ==========================================
# ENGLISH VERSION
# ==========================================

import random
# imports the built-in "random" module into the program so it can generate random choices properly

numbers = "1234567890"
letters = "abcdefghijklmnopqrstuvwxyz"
symbols = "@#*?!&$/+-£¢€¥™✓"
# base variables containing numbers, letters, and symbols as the building blocks for the random password combination.

combined = letters + numbers + symbols
# the combined variable merges the letters, numbers, and symbols variables into one unified string.

name = input("What is your name? Type here: ")
# variable that takes the user's name as input to be combined into one complete password.

length = 5
# length is the variable that determines how many random characters are needed to make the password secure.

random_part = ""
# a new variable acting as a container to store the random character sequence generated from the combined pool of letters, numbers, and symbols.

for k in range(length):
    random_char = random.choice(combined)
    random_part = random_part + random_char
# starts a loop repeating (length) times, which is 5 times or as needed, picking 5 random characters from the letters, numbers, and symbols pool to create password variation.

final_password = name + "_" + random_part
# creates the final password by joining the user's name, an underscore, and the random part generated from the three main variables.

print("Hello", name, "!")
print("Your generated password is:", final_password)
# displays a greeting message to the user and prints the generated password based on all the steps executed above.

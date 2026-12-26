# You Try it!!!
# Write a program that
  # asks the user for a verb
  # Prints 'I can_better than you' where you replace_with the verb.
  # Then prints the verb 5 times in a row separated by spaces.
  # For example, if the user enters run, you print:
  # I can run better than you!
  # 'run run run run run'

# Ask the user for a verb
verb = input("Enter a verb: ")

# Print the sentence with the verb inserted
print(f"I can {verb} better than you!")

# Print the verb 5 times separated by spaces
print(((verb + ' ') * 5).strip())

# At this point in execution, the program has completed the following steps:
# User Input:
# The program prompts the user to enter a verb, which is done through the input() function.
# The user enters the verb "run".
# Storing the Input:
# The entered verb "run" is stored in the variable verb.
# First Output:
# The program prints a formatted message using an f-string: I can {verb} better than you!
# Since verb contains "run", the output reads: I can run better than you!.
# Second Output (Line 8):
# The program executes line 8: print(((verb + ' ') * 5).strip()).
# Here’s what this line does:
# Concatenation: verb + ' ' produces the string "run ".
# Repetition: Multiplying this string by 5 ((verb + ' ') * 5) results in "run run run run run ", which contains the verb repeated 5 times, followed by a space.
# Stripping: The .strip() method removes any extra spaces from the beginning and end, resulting in "run run run run run".
# The final output on the terminal is run run run run run, with each "run" separated by a space. Thus, at this point, the program outputs the repeated verb as expected.
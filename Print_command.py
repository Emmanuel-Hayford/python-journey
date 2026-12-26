# Multiple print statements can be displayed
a = 1
b = "z"
c= "?"
print(a, b, c)

text = input('Type anything: ')
print(5*text)

# input always returns a str, must cast if working with numbers
num1 = input("Type a number: ")
print(5*num1)

num2 =int(input("Type a number: "))
print(5*num2)

# You Try it!!!
# Write a program that
  # asks the user for a verb
  # Prints 'I can_better than you' where you replace_with the verb.
  # Then prints the verb 5 times in a row separated by spaces.
  # For example, if the user enters run, you print:
  # I can run better than you!
  # 'run run run run run'

x = "Choose a verb: "
y = input(x)
print("I can", y, "better than you!")
print(((y + " ")*5).strip())  # Use .strip() to remove trailing spaces

# Changes Made:
#I added .strip() at the end of the repeat operation.
# The .strip() method removes any leading or trailing whitespace from the string, which will clean up the extra space at the end.

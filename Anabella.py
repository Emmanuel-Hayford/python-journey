x = "Type letter B.\n"
y = input(x)
print()
# Check if the input is either 'A' or 'a'
if y == "B" or y == "b": # This same line can be expressed as if y.lower() == "b"
    print("Correct!")
else:
    print("Wrong!Try again.")

# Use a loop to keep asking until the user gets it right
while True:
    y = input(x)
    if y == "B" or y == "b":
        print("Correct!")
        # exit the loop if the answer is correct
        break
    else:
        print("Wrong! Try again.")

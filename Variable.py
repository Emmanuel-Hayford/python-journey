# Strings are immutable; cannot be changed. Ex s ='car' s[0] = 'b' will be an error
#You can create new objects that are versions of the original one

s = "car"
s = "b" + s[1:len(s)]
print(s)

# Explanation
# Initial Value of s: Before this line executes, s is "car".
# String Slicing: The expression s[1:len(s)] takes a slice of the string s. Here's how it works:
# s[1:] retrieves all characters from the second character to the end of the string. For "car", this results in "ar".
# The len(s) function returns the length of the string. In this case, len(s) is 3.
# But since s[1:] already goes to the end of the string, len(s) is not strictly necessary here.
# So, s[1:len(s)] performs the same effect as s[1:], resulting in "ar".
# Concatenation: The "b" before the slice means that the code is creating a new string by concatenating "b" with "ar". Thus, the result of the concatenation is "bar".
# Assignment: The new string "bar" is then assigned back to the variable s, replacing its old value.
# Therefore, after line 2 executes, s now holds the value "bar". This is why the output of print(s) at line 3 is "bar".
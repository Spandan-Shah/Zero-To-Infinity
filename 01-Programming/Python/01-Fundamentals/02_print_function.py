"""
Zero-To-Infinity
Domain   : Programming
Language : Python
Chapter  : 01 - Fundamentals
Program  : 02 - Print Function
Author   : Spandan Shah

Objective:
    Understand the print() function, multiple arguments,
    separators, end parameters and escape sequences.
"""

"""
What is the print() function?
The print() function is a built-in Python function used to display values on the screen.

Syntax
print(*objects, sep=" ", end="\n")


- objects — Values to display.
- sep — Separator between multiple values. Default is a space.
- end — Value appended after printing. Default is a newline.

"""

# 1. Printing a string
print("Zero To Infinity")

# 2. Printing numeric values
print(100)
print(3.14)

# 3. Printing multiple values
print("Python", "DSA", "Cybersecurity")

# 4. Using a custom separator
print("Python", "DSA", "Cybersecurity", sep=" | ")

# 5. Using the end parameter
print("Hello", end=" ")
print("World")

# 6. Printing on multiple lines
print("Python\nJava\nC++")

# 7. Using tab spacing
print("Name:\tSpandan Shah")

# 8. Printing quotation marks
print("Learning \"Python\"")

# 9. Printing a backlash
print("C:\\Python")

# 10. Printing a repeated string 
print("=" * 30)

"""
11. A. sep parameter
Defines what appears between multiple values.
"""

print("Python", "DSA", "ML", sep=" ")
print("Python", "DSA", "ML", sep=" | ")
print("Python", "DSA", "ML", sep="-")
print("Python", "DSA", "ML", sep=",")

# Carriage Return
print("Hello\rSpandan")
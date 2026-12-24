"""

M:\Zero-To-Infinity\Python
M:\Zero-To-Infinity\Python
He said, "Never stop learning."
It's my engineering journey.

"""

print("M:\\Zero-To-Infinity\\Python")
print(r"M:\Zero-To-Infinity\Python")
print("He said, \"Never stop learning.\"")
print("It\'s my engineering journey.")

'''

r stands for raw string.

1. Without a raw string
print("C:\new\test")


Python interprets:
- \n as a newline.
- \t as a horizontal tab.
Output:
C:
ew     est


2. Using double backslashes
print("C:\\new\\test")

Output:
C:\new\test

Here, \\ represents a single backslash.


3. Using a raw string
print(r"C:\new\test")

Output:
C:\new\test

By adding r before the string, Python treats the backslashes as literal characters in this example.


---------------------------------------------------------------------
Statement	Output
"print(""Hello\nWorld"")"	Hello and World on separate lines
"print(r""Hello\nWorld"")"	Hello\nWorld
"print(r""Hello\\World"")"	Hello\\World
---------------------------------------------------------------------

'''


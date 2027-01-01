"""
============================================================
                 04. DOCSTRINGS IN PYTHON
============================================================

1. DEFINITION
------------------------------------------------------------

Docstring stands for Documentation String.

A docstring is a special string used to describe the purpose,
functionality, behaviour and usage of a Python module,
function, class or method.

It allows developers to understand what a particular piece
of code does without reading its entire implementation.

Python provides built-in mechanisms to access docstrings
during program execution.
"""

"""
2. WHY DO WE NEED DOCSTRINGS?
------------------------------------------------------------

Imagine working on a software project containing thousands
of lines of code developed by multiple engineers.

Understanding every function by reading its implementation
would require considerable time and effort.

Docstrings help developers understand:

    - What the code does.
    - Why a particular component exists.
    - What input values are required.
    - What output values are returned.
    - What exceptions may occur.
    - How a particular component should be used.

Advantages:

    - Improves code readability.
    - Simplifies code maintenance.
    - Encourages code reusability.
    - Improves collaboration between developers.
    - Supports automatic documentation generation.
    - Helps new developers understand existing projects.
"""

"""
3. SYNTAX
------------------------------------------------------------

Docstrings are generally written using triple double quotes.

Single-line Docstring:

    '''Display a welcome message.'''


Multi-line Docstring:

    '''
    Calculate the square of a number.

    Accept a numeric value and return its square.
    '''


Both triple single quotes and triple double quotes are
supported by Python.

However, triple double quotes are recommended according
to PEP 257 conventions.
"""

"""
4. TYPES OF DOCSTRINGS
------------------------------------------------------------

A. Module Docstring

    A module is a Python file containing Python code.

    A module docstring describes the overall purpose,
    functionality and responsibilities of the file.

    It must appear as the first statement of the module.


B. Function Docstring

    A function is a reusable block of code designed
    to perform a specific task.

    A function docstring describes:

        - Purpose of the function.
        - Input parameters.
        - Return values.
        - Possible exceptions.
        - Usage instructions.


C. Class Docstring

    A class is a blueprint used to create objects.

    A class docstring describes the purpose, attributes,
    methods and behaviour of a class.


D. Method Docstring

    A method is a function associated with a class.

    A method docstring describes the operation performed
    by that particular method.
"""

"""
5. RULES OF DOCSTRINGS
------------------------------------------------------------

    1. A docstring must be the first statement of
       the component it documents.

    2. Comments and blank lines may appear before
       a docstring.

    3. Triple double quotes are recommended.

    4. Docstrings can be single-line or multi-line.

    5. Not every triple-quoted string is a docstring.

    6. Docstrings are normally accessible during
       program execution.

    7. Python provides the __doc__ attribute and
       help() function to access documentation.
"""

"""
6. UNDERSTANDING THE __doc__ ATTRIBUTE
------------------------------------------------------------

__doc__ is a special Python attribute that provides
access to the documentation string of an object.

The double underscores before and after the word doc
indicate a special Python name.

These names are commonly known as Dunder Names.

Dunder stands for Double Underscore.

Examples:

    __doc__
    __name__
    __init__
    __str__

Syntax:

    object.__doc__

Examples:

    print.__doc__
    len.__doc__
    input.__doc__
    type.__doc__

Using __doc__ directly inside a Python file provides
access to the module's documentation string.

If a user-defined function does not contain a docstring,
its __doc__ attribute normally contains None.
"""


# 01. Accessing Module Docstring

print(__doc__)


# 02. Accessing Documentation of print()

print("\nDocumentation of print():")
print(print.__doc__)


# 03. Accessing Documentation of len()

print("\nDocumentation of len():")
print(len.__doc__)


# 04. Accessing Documentation of input()

print("\nDocumentation of input():")
print(input.__doc__)


# 05. Accessing Documentation of type()

print("\nDocumentation of type():")
print(type.__doc__)


# 06. Accessing Documentation of int()

print("\nDocumentation of int():")
print(int.__doc__)

"""
7. UNDERSTANDING THE help() FUNCTION
------------------------------------------------------------

help() is a built-in Python function used to display
documentation about Python objects.

It provides formatted information about an object's
purpose, syntax, parameters and behaviour.

Syntax:

    help(object)

Examples:

    help(print)
    help(len)
    help(input)
    help(str)

The help() function can provide additional information
such as function signatures, methods and inheritance.

It is particularly useful when learning unfamiliar
libraries, frameworks and built-in functions.

When we write help(len), we pass the function itself
to help() so that Python can display its documentation.

Writing help(len()) would attempt to execute len()
without an argument and produce a TypeError.
"""


# 07. Using the help() Function

help(len)


# 08. Accessing print() Documentation Using help()

help(print)

"""
8. DIFFERENCE BETWEEN COMMENTS AND DOCSTRINGS
------------------------------------------------------------

COMMENTS

    - Written using the hash symbol.
    - Explain implementation details.
    - Ordinary comments are ignored during execution.
    - Cannot be accessed using __doc__.
    - Mainly intended for developers reading source code.


DOCSTRINGS

    - Conventionally written using triple double quotes.
    - Document functionality and usage.
    - Normally accessible during program execution.
    - Can be accessed using __doc__.
    - Can be displayed using help().
    - Support automatic documentation generation.


A comment generally explains why something is implemented
in a particular way.

A docstring generally explains what a component does
and how it should be used.
"""


# 09. User-Defined Function with Docstring

def display_message():
    """Display a motivational message for continuous learning."""

    print("Learn without limits.")
    print("Build beyond boundaries.")


print(display_message.__doc__)

display_message()


# 10. User-Defined Function without Docstring

def welcome():
    print("Welcome to Zero To Infinity")


print(welcome.__doc__)

"""
9. MULTI-LINE STRINGS VS DOCSTRINGS
------------------------------------------------------------

A multi-line string is a string that extends across
multiple lines using triple quotes.

A docstring is a string that Python recognises as
documentation because of its position.

Not every multi-line string is a docstring.

A standalone string appearing after another executable
statement is not the module's docstring.

Python recognises a string literal as the primary
docstring when it is the first statement of a module,
function, class or method.

In this Python file, only the first documentation block
containing the definition is the module docstring.

The remaining standalone multi-line strings are used
as educational notes.
"""


# 11. Ordinary Multi-line String

message = """
Welcome to Zero To Infinity.
Learn without limits.
Build beyond boundaries.
"""

print(message)


# 12. String Appearing After an Executable Statement

def demonstrate_string():
    print("Python Programming")

    """This string is not a function docstring."""


print(demonstrate_string.__doc__)
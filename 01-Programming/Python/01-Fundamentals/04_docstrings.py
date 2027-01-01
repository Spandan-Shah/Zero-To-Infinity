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
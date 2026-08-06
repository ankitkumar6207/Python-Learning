# Modules, Packages & Libraries in Python 
# • What is Module
# • Create & Use a Module
# • What is Package
# • What is Library
# • Python pip 
# • Most used Libraries

# 1 >>Modules in Python
# A module is a single Python file (.py) containing Python code. It can include functions, classes, and variables that you can reuse in other programs.


# Why use modules?
# • To organize code into smaller, manageable chunks.
# • To reuse code across multiple programs


# python file is module only 

# Use the module:
import mymodule
mymodule.say_hello("Madhav") 
# Output: Hello, Madhav!


# 2 >>Packages in Python 
# A package is a collection of modules organized in directories (folders) with an __init__.py 
# file. It allows you to structure your Python projects logically.

# Why use packages? 
# • To group related modules together.
# • To create larger applications or libraries.

# Structure Example:
# my_package/
    #  __init__.py
    #  math_utils.py
    #  string_utils.py


# Use the package:
# Syntax: from my_package import <package_name>
# Example: from my_package import math_utils, string_utils


# Libraries in Python 
# A library is a collection of modules and packages that provide pre-written functionality for your program. Libraries are typically larger and more feature-rich than packages or  modules.

# Why use libraries?
    # To avoid writing common functionality from scratch.
    # To leverage powerful tools developed by the community.
# Example: Python has many popular libraries, such as: 
# • Pandas: For data manipulation.
# • Matplotlib: For plotting and visualization

# Using a library (Pandas):
import pandas as pd


# Python PIP 
# pip stands for "Pip Installs Packages". It is the package manager for Python that allows you to install, update, and manage Python libraries (packages) from the Python Package Index (PyPI).
        
# Think of pip as an app store for Python libraries. You use it to search, install, and manage Python tools, just like downloading apps on your phone.

# When you use pip install <package_name>, it:
#         • Connects to PyPI (Python Package Index) online.
#         • Downloads the specified library or package.
#         • Installs it into your Python environment.



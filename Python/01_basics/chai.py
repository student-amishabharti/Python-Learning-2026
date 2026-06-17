from hello_chai import chai

chai("ginger tea")
"""
This video serves as a beginner's guide to using Python in the shell/terminal, focusing on how to interact with the Python interpreter, handle errors, and manage modules.

Key Highlights:

Working with the Python Shell: The host demonstrates how to open the Python shell (by typing python or python3 in the terminal) and explains that while it's useful for quick testing and code experimentation (4:23 - 5:57), code written there is not saved like in a file.
Common Errors: The video highlights two common pitfalls for beginners:
NameError: Occurs when you try to use a variable that hasn't been defined (6:49 - 7:22).
IndentationError: Explains the importance of proper spacing (tabs/spaces) when writing code blocks like loops (10:34 - 11:27).
Modules and Importing: The host explains how to use pre-existing code by importing standard modules like os (for system operations) and sys (for system-specific parameters) (7:26 - 9:15, 11:44 - 12:38).
Custom Module Imports: You can import your own Python files (like hello_chai.py) into the shell to test functions directly (12:41 - 14:38).
Reloading Modules: A key lesson is how to handle changes made to a file while the shell is still running. By using importlib.reload(), you can update the shell's memory without having to restart the entire session (16:00 - 18:49).
This video establishes the foundational knowledge necessary before moving on to deeper topics like variables, objects, and advanced data types.
"""



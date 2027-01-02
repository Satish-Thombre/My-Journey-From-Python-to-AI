# - __name__ is a built-in special variable in Python.
# - It identifies how a Python module is being executed.
# - If a file runs directly, __name__ contains "__main__".
# - If a file is imported, __name__ contains its module name.
# - It is commonly used to control the execution of the main function.

def Display():
    print("Inside the disply : ",__name__)

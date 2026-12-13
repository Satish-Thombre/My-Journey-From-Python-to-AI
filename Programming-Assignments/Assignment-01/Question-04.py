#Question-04.py
#Purpose of getsizeof() function.
#why is memory size different for different data types?

#Answer :
#getsizeof() function is used to get the size of an object in bytes.
#memory size is differ because different data types holds differnt amount of data 
# and have different internal structures. 
# For example, integer requires less memory than a list or a string, 
# which can hold multiple elements or characters. 


import sys

x = 10
b = [10]
print(sys.getsizeof(x))
print(sys.getsizeof(b))
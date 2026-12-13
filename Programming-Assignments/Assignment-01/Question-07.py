#Question
#Why does the input() fuction always return string value ?
#How we can covert it into another data type ?

#Answer : 
# input() function always returns string value by default
# because it is designed to read user input as text.
# To convert the string value returned by input() into another data type using typecasting.

Age = int(input("Enter your age : "))
print(type(Age))
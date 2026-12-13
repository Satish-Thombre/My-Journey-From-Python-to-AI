#Question
#what does the id() funtion return?
#is the value returned by the id() function same for holding the same value of variable?
# Answer : 
#Id() function returns the memory address of the variable.
# yes , the value returned by the id() function is same for holding the same value of variable.  
# it's for immutable data types like integer, string, tuple etc. 
#but for mutable data types like list, dictionary etc. the value returned by the id() function is different for holding the same value of variable.

#Cross checked with below code snippet.
#for integer - same addresses
a = 10
b = 10

print(id(a)) #same memory address for both values
print(id(b)) #same memory address for both values

#for list - different addresses
a = [1,2,3]
b = [1,2,3]

print(id(a)) #different address
print(id(b)) #different address
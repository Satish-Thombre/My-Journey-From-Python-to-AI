# Question -6

# Write a program to display ?
# Data type , Memory address and size in bytes of variable entered by user

# Answer : 
from sys import getsizeof

def exam_result(No):
  if No >= 35:
    return True
  else:
    return False

# exam_result = lambda No: No >=35 ---> Using lambda function.

def main():
  Marks = int(input("Please enter Marks : "))

  Result = exam_result(Marks)

  if Result == True:
    print("Congratulations..!!, you passed")
  else:
    print("Sorry..you failed")

  print("Data type of Marks :",type(Marks))
  print("Memory address : ", id(Marks))
  print("Size of mark variable : ", getsizeof(Marks))

if __name__ == "__main__":
  main()
  

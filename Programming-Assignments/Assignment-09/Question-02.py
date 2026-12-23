# Write a program which contain one function ChkGreater() that accepts two numbers and print the greater number.

def ChkGreater(No1,No2):
    if No1 > No2:
      return True
    else:
      return False
      
def main():
  Value1 = int(input("Please enter first number :" ))
  Value2 = int(input("Please enter second number :" ))

  Result = ChkGreater(Value1,Value2)
  
  if Result == True:
    print(Value1," is greater than",Value2)
  else:
    print(Value2," is greater than",Value1)

if __name__ == "__main__":
  main()

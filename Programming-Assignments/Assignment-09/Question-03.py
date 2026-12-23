# Write a program which accept one number and print square of that number

def square(No1):
  Ans = No1 * No1
  return Ans

def main():
  Value = int(input("Please enter number to get square of it : "))

  Ans = square(Value)

  print("Square is ", Ans)

if __name__ == "__main__":
  main()

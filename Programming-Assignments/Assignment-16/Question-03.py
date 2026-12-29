# Write a program which contains one function names as Add() which accepts
# two numbers from user and return addition of that two numbers.

def Add(No1 , No2):
    return No1 + No2

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Ans = Add(Value1,Value2)
    print("Addition is : ",Ans)

if __name__ == "__main__":
    main()

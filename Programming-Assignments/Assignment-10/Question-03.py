# Write a program which accepts one number and prints factorial of that number.

def factorial(No):
    Result = 1
    for i in range(No,0,-1):
        Result = Result * i
    return Result

def main():
    Value = int(input("Enter number : "))

    Ans = factorial(Value)
    print("Factorial of it : ",Ans)

if __name__ == "__main__":
    main()

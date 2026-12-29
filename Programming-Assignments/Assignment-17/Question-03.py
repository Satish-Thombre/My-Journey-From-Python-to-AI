# Write a program which one number from user and return it's factorial

def factorial(No):
    mul = 1
    for i in range(1,No+1):
        mul = mul * i

    return mul

def main():
    No1 = int(input("Enter number to calculate facorial : "))

    Ans = factorial(No1)
    print("Factorial of provided number is : ",Ans)

if __name__ == "__main__":
    main()

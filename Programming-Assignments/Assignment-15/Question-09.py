# Write a lambda function which accepts two numbers and return multiplication.

mul_num = lambda A,B : A * B

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    Ans = mul_num(No1,No2)

    print("Multiplication is : ",Ans)

if __name__ == "__main__":
    main()

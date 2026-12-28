# write a lambda function which accepts two numbers and returns multiplication.

mul = lambda A, B : A * B

def main():
    No1 = int(input("first number : "))
    No2 = int(input("second number : "))

    Ans  = mul(No1,No2)
    print("Multiplication is : ",Ans)

if __name__ == "__main__":
    main()

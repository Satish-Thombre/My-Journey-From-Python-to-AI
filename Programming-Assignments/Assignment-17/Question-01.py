from Arithmetic import Add,Sub,Mul,Div

def main():

    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    Ret1 = Add(No1,No2)
    print("Addition is : ",Ret1)

    Ret2 = Sub(No1,No2)
    print("Substraction is : ",Ret2)

    Ret3 = Mul(No1,No2)
    print("Multiplication is : ",Ret3)

    Ret4 = Div(No1,No2)
    print("Division is : ",Ret4)

if __name__ == "__main__":
    main()
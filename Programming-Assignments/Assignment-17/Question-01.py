#Create one module named as Arithmetic which contains 4 functions as Add() for addition, Sub() for subtraction, Mult() for multiplication and Div() for division.
#All functions accepts two parameters as number and perform the operation. Write one python program which call all the functions from Arithmetic module 
#by accepting the parameters from user.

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

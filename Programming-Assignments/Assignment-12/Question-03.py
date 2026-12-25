# Write a program which accepts two numbers and prints addition , subtraction , multiplication
# and division

def Addition(No1,No2):
    Add = No1 + No2 
    return Add

def Substraction(No1,No2):
    Sub = No1 - No2 
    return Sub

def Multiplicaation(No1,No2):
    Mul = No1 * No2 
    return Mul

def Division(No1,No2):
    Div = No1 / No2 
    return Div

def main():
    Value1 = int(input("Please enter first number :"))
    Value2 = int(input("Please enter second number :"))

    Result = Addition(Value1,Value2)
    print("Addition is :",Result)

    Result = Substraction(Value1,Value2)
    print("Substraction is :",Result)

    Result = Multiplicaation(Value1,Value2)
    print("Multiplicaation is :",Result)

    Result = Division(Value1,Value2)
    print("Division is :",Result)

if __name__ == "__main__":
    main()

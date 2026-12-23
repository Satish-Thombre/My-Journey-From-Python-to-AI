# Write a program which accept one number and prints multiplication table of that number.

def MulTable(No): # using list
    mul = []
    for i in range(1,11):
        Ans = No * i
        mul.append(Ans)
    return mul

def MulTable1(No): # just print number
    for i in range(1,11):
        Ans = No * i
        print(Ans,end=' ')  # keyword argumment.

def main():
    Value = int(input("Please number for multiplication table :"))

    Result = MulTable(Value)
    print("Multiplication table using list:" , Result)
    
    MulTable1(Value)
    
if __name__ == "__main__":
    main()

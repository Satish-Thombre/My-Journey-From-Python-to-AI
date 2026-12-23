# Write a program which accepts one number and print odd numbers till that numbers.

def OddNumber(No):#using list
    Result = []
    for i in range(1,No+1):
        if (i % 2 != 0):
            Result.append(i)
    return Result

def OddNumber1(No): # without list
    for i in range(1,No+1):
        if (i % 2 != 0):
            print(i,end= " ")

def main():
    Value = int(input("Please enter number : "))

    Ans = OddNumber(Value)
    print("Odd Number : ",Ans)

    Ans1 = OddNumber1(Value)

if __name__ == "__main__":
    main()

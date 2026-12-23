# Write a program which accepts one number and print even numbers till that numbers.

def evenNumber(No): #using list
    Result = []
    for i in range(1,No+1):
        if (i % 2 == 0):
            Result.append(i)
    return Result

def evenNumber1(No): # without list 
    for i in range(1,No+1):
        if (i % 2 == 0):
            print(i,end=" ")

def main():
    Value = int(input("Please enter number : "))

    Ans = evenNumber(Value)
    print("Even numbers : ",Ans)

    Ans1 = evenNumber1(Value)

if __name__ == "__main__":
    main()



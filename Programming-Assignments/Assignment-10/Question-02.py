# Write a program which accepts one number and print sum of first N Natural numbers.

def NaturalNo(No):
    Result = 0
    for i in range(1,No+1):
        Result = Result + i
    return Result

def main():
    Value = int(input("enter number : "))

    sum = NaturalNo(Value)
    print("Sum of natural numbers : ",sum)

if __name__ == "__main__":
    main()
    

# Write a program which accepts one number and prints sum of digits.

def SumDigit(No): # by converting int to str
    num = str(No)
    sum = 0
    for i in num:
        number = int(i)
        sum = sum + number
    return sum

def main():
    Value = int(input("Please enter number : "))

    Result = SumDigit(Value)
    print("Sum of digit is : ",Result)

if __name__ == "__main__":
    main()

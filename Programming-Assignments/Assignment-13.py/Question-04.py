# Write a program which accepts one number and prints binary equivalent.

def binary(No):
    Ans = bin(No)[2:]
    return Ans

def main():
    value = int(input("Please enter the number for binary : "))

    Result = binary(value)
    print("Binary number is : ",Result)

if __name__ == "__main__":
    main()

# write a lambda function which accepts two numbers and returns addition.

Addition = lambda A,B : A + B

def main():
    No1 = int(input("First number : "))
    No2 = int(input("second number : "))

    Result = Addition(No1,No2)
    print("Addition is : ",Result)

if __name__ == "__main__":
    main()

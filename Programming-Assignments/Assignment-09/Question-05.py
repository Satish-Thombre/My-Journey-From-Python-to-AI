# Write a program which accepts number and checks whether it is divisible by 3 and 5

def ChkDivision(No1):
    if (No1 % 3 == 0) and (No1 % 5 == 0):
        return True
    else:
        return False

def main():
    Value1 = int(input("Please enter number : "))

    Result = ChkDivision(Value1)

    if Result == True:
        print("Provided number is divisible by 3 and 5")
    else:
        print("Provided number is not divisible by 3 and 5")

if __name__ == "__main__":
    main()

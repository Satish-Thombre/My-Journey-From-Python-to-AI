# Write a program which contain one function that accept one number from user
# and returns true if number is divisible by 5 otherwise return false.

def Check_num(No):
    if (No % 5 == 00):
        return True
    else:
        return False

def main():
    No1 = int(input("Enter first number : "))

    print(Check_num(No1))

if __name__ == "__main__":
    main()

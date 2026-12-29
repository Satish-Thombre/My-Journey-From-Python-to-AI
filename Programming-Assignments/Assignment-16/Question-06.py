# Write a program which accept number from user and check whether that number is
# positive or negative or zero.

def check_num(No):
    if No > 0:
        print("Positive number")
    elif No < 0:
        print("Negative Number")
    else:
        print("Zero")

def main():
    value = int(input("Enter number : "))

    Ans = check_num(value)

if __name__ == "__main__":
    main()

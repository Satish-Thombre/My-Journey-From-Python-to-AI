# Write a program which contains one function names as ChkNum() which accept one
# parameter as number. if number is even then it should display "Even Number"
# otherwise display "Odd Number" on console.

def CheNum(No):
    if (No % 2 == 0):
        return True
    else:
        return False

def main():
    No1 = int(input("Please enter number : "))

    Ans = CheNum(No1)

    if Ans:
        print("Even number ")
    else:
        print("Odd number")

if __name__ == "__main__":
    main()

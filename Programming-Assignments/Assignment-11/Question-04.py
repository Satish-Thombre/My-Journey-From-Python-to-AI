# Write a program which accepts one number and print reverse of that number.

def RevStr(no):
    ans = ""

    for i in str(no):
        ans = i + ans
    return ans

def main():
    Number = int(input("Please enter number : "))

    Ans = RevStr(Number)
    print("Reverse number is : ",Ans)

if __name__ == "__main__":
    main()

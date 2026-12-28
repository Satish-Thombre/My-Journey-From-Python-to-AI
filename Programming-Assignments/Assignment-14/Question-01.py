# Write a lambda function which accpets one number and returns square of that number.

squareNum = lambda A: A*A

def main():
    No1 = int(input("Please enter number : "))

    Ans = squareNum(No1)

    print("Suqare of number :",Ans)

if __name__ == "__main__":
    main()

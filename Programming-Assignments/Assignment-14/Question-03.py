# Write a lambda function which accpets two numbers and return minimum number.

minNum = lambda A,B: A if A < B else B

def main():
    No1 = int(input("First number : "))
    No2 = int(input("Second number : "))

    Ans = minNum(No1,No2)

    print("Minimu Number : ",Ans)

if __name__ == "__main__":
    main()

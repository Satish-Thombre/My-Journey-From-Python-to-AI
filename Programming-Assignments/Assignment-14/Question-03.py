# Write a lambda function which accpets two numbers and return maximum number number.

max_num = lambda A,B: A if A > B else B

def main():
    No1 = int(input("enter first number : "))
    No2 = int(input("enter second number : "))

    Ans = max_num(No1,No2)

    print('maximum number is :',Ans)

if __name__ == "__main__":
    main()

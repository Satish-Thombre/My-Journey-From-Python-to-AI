# Write a lambda function which accepts three numbers and return largest number.

largest_num = lambda A,B,C:A if A > B else B and A if A > C else C and B if B > C else C
# largest_num = lambda A,B,C:max(A,B,C)

def main():
    No1 = int(input("Enter first number :"))
    No2 = int(input("Enter second number :"))
    No3 = int(input("Enter three number :"))

    Ans = largest_num(No1,No2,No3)
    print("largest number is : ",Ans)

if __name__ == "__main__":
    main()

# write a lambda function which accepts three numbers and returns largest numbers.

# largest_num = lambda A,B,C : max(A,B,C)
largest_num = lambda A,B,C : A if A > B else B and A if A > C else C and B if B > C else C

def main():
    No1 = int(input("first number : "))
    No2 = int(input("second number : "))
    No3 = int(input("third number : "))

    Result = largest_num(No1,No2,No3)

    print("Largest number is : ",Result)

if __name__ == "__main__":
    main()

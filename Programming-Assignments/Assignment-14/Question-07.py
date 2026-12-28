# write a lambda function which accepts one number and return True if divisible by 5.

divisible = lambda A: A % 5 == 0

def main():
    No = int(input("enter number : "))

    Ans = divisible(No)
    print(Ans)

if __name__ == "__main__":
    main()

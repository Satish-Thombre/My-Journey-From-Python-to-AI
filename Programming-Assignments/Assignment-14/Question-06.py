# write a lambda function which accepts one number and return True if number is odd 
# otherwise false

is_odd = lambda A: A % 2 != 0

def main():
    No = int(input("enter number : "))

    Ans = is_odd(No)

    print(Ans)

if __name__ == "__main__":
    main()

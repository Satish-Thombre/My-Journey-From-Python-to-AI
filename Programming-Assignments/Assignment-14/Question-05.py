# write a lambda function which accepts one number and return True if number is even 
# otherwise false

is_even = lambda A: A % 2 == 0

def main():
    No = int(input("enter number : "))

    Ans = is_even(No)
    print(Ans)

if __name__ == "__main__":
    main()

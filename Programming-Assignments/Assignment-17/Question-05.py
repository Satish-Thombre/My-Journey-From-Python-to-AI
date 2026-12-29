# Write a program which accepts one number from the user 
# And checks whether the number is prime or not.

def is_prime(No):
    if No <= 1:
        return False
    for i in range(2,No):
        if (No % i == 0):
            return False
    return True

def main():
    No1 = int(input("Enter number : "))

    Ans = is_prime(No1)

    if Ans:
        print("Prime number")
    else:
        print("it is not prime number : ")

if __name__ == "__main__":
    main()





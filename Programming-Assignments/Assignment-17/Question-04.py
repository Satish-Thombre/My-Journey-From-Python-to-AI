# Write a program which accept one number from user and return addition of it's factors.

def Add_factor(No):
    sum = 0
    for i in range(1,No+1):
        if (No % i == 0):
            sum = sum + i
    return sum

def main():
    No1 = int(input("Enter number : "))

    Ans = Add_factor(No1)
    print("Addition of factor is : ",Ans)

if __name__ == "__main__":
    main()

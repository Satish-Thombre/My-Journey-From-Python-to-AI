# Write a program which accepts number from user and return addition of digit in that
# number

def Sum_digit(No):
    No = str(No)
    sum = 0
    for i in No:
        no1 = int(i)
        sum = sum + no1
    return sum

def main():
    No1 = int(input("Please enter number : "))

    Ans = Sum_digit(No1)
    print("No of digits : ",Ans)

if __name__ == "__main__":
    main()

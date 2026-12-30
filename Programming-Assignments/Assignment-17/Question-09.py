# Write a program which accepts number from user and return number of digits 
# in that number.

def digit(No):
    No = str(No)
    return len(No)

def main():
    No1 = int(input("Please enter number : "))

    Ans = digit(No1)
    print("No of digits : ",Ans)

if __name__ == "__main__":
    main()

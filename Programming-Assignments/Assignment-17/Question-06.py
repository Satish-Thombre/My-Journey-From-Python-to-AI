# write a program which accept one number and return * pattern.

def star_pattern(No):
    for i in range(No+1,1,-1):
        print("* "*No)
        No = No - 1

def main():
    No1 = int(input("Enter number : "))

    star_pattern(No1)

if __name__ == "__main__":
    main()

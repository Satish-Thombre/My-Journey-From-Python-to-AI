# Write a program which accept one number and display pattern with "*"

def star_pattern(No):
    for i in range(1,No+1):
        print("* "*No)

def main():
    No = int(input("Enter number : "))

    star_pattern(No)

if __name__ == "__main__":
    main()

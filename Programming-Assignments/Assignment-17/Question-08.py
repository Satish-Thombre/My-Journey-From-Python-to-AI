# write a program which accept one number and display pattern.

def pattern(No):

    for j in range(1,No+1):
        for i in range(1,j+1):
            print(i,end=' ')
        print(" ")

def main():
    No = int(input("Enter number : "))

    pattern(No)

if __name__ == "__main__":
    main()

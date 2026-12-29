# write a program which accept one number and to return number pattern.

def num_pattern(No):
    for i in range(1,No+1):
        for j in range(1,No+1):
            print(j,end="  ")
        print(" ")

def main():
    No1 = int(input("Enter number : "))

    num_pattern(No1)

if __name__ == "__main__":
    main()

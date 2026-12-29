# Write a prpgram which accpet number from user and print that number of "*" on screen.

def star(No):
    for i in range(No):
        print("*",end=" ")

def main():
    No = int(input("Enter number : "))

    star(No)

if __name__ == "__main__":
    main()

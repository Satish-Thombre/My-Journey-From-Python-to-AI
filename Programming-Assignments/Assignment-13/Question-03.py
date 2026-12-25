# Write a program which accept one number and checks whether it is perfect number or not.

def perfectNo(No1):
    Plist = []
    for i in range(1,No1):
        if (No1 % i == 0):
            Plist.append(i)
    sum = 0
    for j in Plist:
        sum = j + sum

    if sum == No1:
        return True

def main():
    number = int(input("Please enter number : "))

    result = perfectNo(number)

    if result == True:
        print("perfect number")
    else:
        print("It's not perfect number")

if __name__ == "__main__":
    main()

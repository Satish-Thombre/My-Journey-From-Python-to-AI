# Write a program which accept N Numbers from user and stor it into list
# Accept one another number from user and return frequency of that number from list.

def check_freq(Data):
    freq_no = int(input("Element to search : "))
    count = 0
    for i in Data:
        if freq_no == i:
            count = count + 1
    return count

def main():

    Data = []
    Size = int(input("Number of elements : "))
    print("Please enter elements :")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Ans = check_freq(Data)
    print("frequency of provided number is : ",Ans)

if __name__ == "__main__":
    main()

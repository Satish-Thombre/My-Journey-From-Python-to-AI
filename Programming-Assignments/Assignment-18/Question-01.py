# Write a program which accept N Numbers from user and stor it into list
# Return addition of all elements from that list.

def Addition(Numbers):
    sum = 0
    for i in Numbers:
        sum = sum + i
    return sum

def main():
    Data = []
    Size = int(input("Enter no of elements : "))
    print("Please enter elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Result = Addition(Data)
    print("Addition of List : ",Result)

if __name__ == "__main__":
    main()

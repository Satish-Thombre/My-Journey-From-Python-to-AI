# Write a program which accept N Numbers from user and stor it into list
# Return maximum number from that list.

def max_number(No):
    no1 = No[0]
    for i in No:
        if i >= no1:
            no1 = i
    return no1

def main():
    Data = []
    Size = int(input("Enter no of elements : "))
    print("Please enter elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Result = max_number(Data)
    print("Maximum number is : ",Result)

if __name__ == "__main__":
    main()

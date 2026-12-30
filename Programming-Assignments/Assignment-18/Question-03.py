# Write a program which accept N Numbers from user and stor it into list
# Return minimum number from that list.

def min_number(No):
    no1 = No[0]

    for i in No:
        if i <= no1:
            no1 = i
    
    return no1

def main():
    Data = []
    Size = int(input("Enter number of elements : "))
    print("Enter elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Ans = min_number(Data)

    print("Minimum from list is : ",Ans)

if __name__ == "__main__":
    main()

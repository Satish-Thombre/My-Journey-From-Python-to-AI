# write a lambda function using filter() which accepts list of numbers and returns a list 
# of odd numbers.

odd_num = lambda A : (A % 2 != 0)

def main():
    Data = []
    Size = int(input("enter no. of elements : "))
    print("Please enter elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Fdata = list(filter(odd_num,Data))
    print("List of odd numbers  : ",Fdata)

if __name__ == "__main__":
    main()

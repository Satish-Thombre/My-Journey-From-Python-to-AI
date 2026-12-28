# write a lambda function using map() which accepts list of numbers and returns a list 
# square of each number.

Sqr_num = lambda A : A*A

def main():
    Data = []
    Size = int(input("Please enter number of elements : "))
    print("enter elements now : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Mdata = list(map(Sqr_num,Data))

    print("Square of each number : ",Mdata)

if __name__ == "__main__":
    main()

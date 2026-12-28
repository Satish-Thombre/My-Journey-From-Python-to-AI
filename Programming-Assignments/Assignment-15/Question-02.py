# write a lambda function using filter() which accepts list of numbers and returns a list 
# of even numbers.

even_num = lambda A : (A % 2 == 0)

def main():
    Data = []
    Size = int(input("Number of elements : "))
    print("enter elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Fdata = list(filter(even_num,Data))
    print("List of even numbers : ",Fdata)

if __name__ == "__main__":
    main()

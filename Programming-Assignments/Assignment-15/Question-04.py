# write a lambda function using filter() which accepts list of numbers 
# And returns addition of all elements.

from functools import reduce
Addition = lambda A,B : A + B

def main():
    Data = []
    Size = int(input("Please enter no. of elements : "))
    print("Please enter elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Result = reduce(Addition,Data)
    print("Addition of accepted list elements : ",Result)

if __name__ == "__main__":
    main()

# write a lambda function using reduce() which accepts list of numbers 
# And returns the minimum element.
from functools import reduce

# min_num = lambda A,B : min(A,B)
min_num = lambda A,B : A if A < B else B

def main():
    Data = []
    Size = int(input("enter number of elements : "))
    print("enter elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Result = reduce(min_num,Data)
    print("minimum number is : ",Result)

if __name__ == "__main__":
    main()

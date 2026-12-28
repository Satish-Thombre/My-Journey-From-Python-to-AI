# write a lambda function using reduce() which accepts list of numbers 
# And returns the maximum element.
from functools import reduce

# max_num = lambda A,B : max(A,B)
max_num = lambda A,B : A if A > B else B

def main():
    Data = []
    Size = int(input("enter number of elements : "))
    print("enter elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Result = reduce(max_num,Data)
    print("Max number is : ",Result)

if __name__ == "__main__":
    main()

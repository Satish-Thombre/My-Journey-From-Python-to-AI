# write a lambda function using filter() which accepts a list of numbers and return list of
# of numbers divisible by both 3 and 5.

Divisible = lambda A : (A % 3 == 0) and ( A % 5 == 0 )

def main():
    Data = []
    Size = int(input("enter no of elements : "))
    print("Please enter elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Result = list(filter(Divisible,Data))

    print("List of numbers divisible by both 3 & 5 : ",Result)

if __name__ == "__main__":
    main()

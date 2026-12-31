from MarvellousNum import ChkPrime

def ListPrime(Data):
    sum = 0
    for i in Data:
        if ChkPrime(i):
            sum = sum  + i
    return sum
    
def main():
    Data = []
    Size = int(input("Enter number of elements : "))
    print("Enter elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Ans = ListPrime(Data)

    print("Addition of prime number is : ",Ans)

if __name__ == "__main__":
    main()






# write a program which accepts one number and checks whether it is prime or not.
from sympy import isprime #SymPy is a Python library for symbolic mathematics. 

def PrimeNumber(No):#Using loop
    if No > 1:
        for i in range(2,No):
            if No % i == 0:
                return False
                break
        else:
            return True
    else:
        return False

def PrimeNumber1(No): #using model
    Ans = isprime(No)
    return Ans

def main():
    Value = int(input("Please enter number : "))

    Result = PrimeNumber(Value)
    Result1 = PrimeNumber1(Value)

    if Result == True and Result1 == True:
        print("It's prime number ")
    else:
        print("It is not prime number")

if __name__ == "__main__":
    main()


# Write a program which accepts one number and prints it's factors.

def factor(Num):
    factors = []
    for i in (range(1,Num+1)):
        if (Num % i == 0):
            factors.append(i)

    return factors

def main():
    number = int(input("Please enter number : "))

    Result = factor(number)

    print("Factors are : ",Result)

if __name__ == "__main__":
    main()

# write a program which accepts one number and print cube of tha number

def cube(Value):
    Ans = Value * Value * Value
    return Ans

def main():
    No1 = int(input("enter number to calculate the cube : "))

    Ans = cube(No1)

    print("Cube of the provided number is : ",Ans)

if __name__ == "__main__":
    main()



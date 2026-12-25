# Write a program which accept one number and prints that many numbers starting from 1.

def SeqNumbers(No):
    Ans = []
    for i in range(No,0,-1):
        Ans.append(i)

    return Ans

def main():
    Value = int(input("Please enter number : "))

    result = SeqNumbers(Value)
    print("Numbers  : ",result)

if __name__ == "__main__":
    main()  

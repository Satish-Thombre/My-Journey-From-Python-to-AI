# Write a lambda function which accpets one number and cube  of that number.

CubeNum = lambda A: A* A * A

def main():
    No = int(input("Please enter number : "))

    Ans = CubeNum(No)
    print("Cube is : ",Ans)

if __name__ == "__main__":
    main()

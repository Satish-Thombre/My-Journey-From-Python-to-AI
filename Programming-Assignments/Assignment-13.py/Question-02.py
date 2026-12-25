# Write a program which accepts radius of circle and prints area of circle.

def AreaCircle(R,P = 3.14):
    Ans = (R * R) * P
    return Ans

def main():
    radius = int(input("Please enter radius of circel : "))

    Result = AreaCircle(radius)
    print("Area of circel : ",Result)

if __name__ == "__main__":
    main()


# Write a program which accepts length and width of rectangle and prints area.

def AreaRec(No1,No2):
    Ans = No1 * No2
    return Ans

def main():
    Length = int(input("Please enter length : "))
    Width = int(input("Please enter width : "))

    Area = AreaRec(Length,Width)
    print("Area of rectangle : ",Area)

if __name__ == "__main__":
    main()
    

# Write a program which accepts marks and diplays grade.

def grade():
    if Marks >= 75:
        print("Distination")
    elif Marks >= 60:
        print("First class")
    elif Marks >= 50:
        print("Second class")
    elif Marks < 50:
        print ("Failed")

def main():
    Marks = int(input("Please enter marks : "))
    grade(Marks)

if __name__ == "__main__":
    main()

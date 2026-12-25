# Write a program which accepts marks and diplays grade.

def grade():
    Marks = int(input("Please enter marks : "))

    if Marks >= 75:
        print("Distination")
    elif Marks >= 60:
        print("First class")
    elif Marks >= 50:
        print("Second class")
    elif Marks < 50:
        print ("Failed")

if __name__ == "__main__":
    grade()

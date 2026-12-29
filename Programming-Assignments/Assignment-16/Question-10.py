# Write a program which accepts name from user and display length of it's name.

def len_str(name):
    return (len(name))

def main():
    name = input("Enter name : ")

    Result = len_str(name)
    print("Length of provided string : ",Result)

if __name__ == "__main__":
    main()

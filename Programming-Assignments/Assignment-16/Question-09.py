# Write a program which display first 10 even numbers on screen.

def even_num(No):
    num = 2
    for i in range(1,No+1):
        print(num,end=" ")
        num = num + 2

def main():
    No = int(input("Enter number : ")) #10

    even_num(No)

if __name__ == "__main__":
    main()


    

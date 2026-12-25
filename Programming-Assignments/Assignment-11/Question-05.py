# Write a program which accepts one number and check whether it is palindrome or not.

def palindrome(No):
    rev = ""
    for i in str(No):
        rev = i + rev

    if int(rev) == No:
        return True

def main():
    value = int(input("please enter number : "))

    Ans = palindrome(value)
    if Ans == True:
        print("palindrome")
    else:
        print("it's no palindrome")
        
if __name__ == "__main__":
    main()
    

# Write a program which one character and checkes whether it is vowel or consonant.

def ChkChar(A):
    vowel = ["a","e","i","o","u"]
    for i in vowel:
        if i == A.lower():
            return True
        return False

def main():
    word = input("Please enter the word : ")

    Ans = ChkChar(word)
    ChkChar(word)

    if Ans == True:
        print("Vowel")
    else:
        print("consonant")

if __name__ == "__main__":
    main()

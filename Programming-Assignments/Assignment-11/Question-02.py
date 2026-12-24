# Write a program which one number and prints count of digit in that number.

def DigitCount(No):
   if No == 0:
       return 1
   num = abs(No) # retrun absolute value of number and removes the negative sign from number
   count = 0
   while num > 0:
       num //= 10 # Floor division (indicated by // here) truncates the decimal and returns the integer result
       count += 1

   return count

def DigitCount1(No): # by coverting int to str and iterate through it.
    Num = str(No)
    count = 0
    for i in Num:
        count += 1
    return count

def main():
    Num = int(input("Please enter number : "))

    result = DigitCount(Num)
    print("Count of digit : ",result)

    result1 = DigitCount1(Num)
    print("Count of digit1 : ",result1)

if __name__ == "__main__":
    main()


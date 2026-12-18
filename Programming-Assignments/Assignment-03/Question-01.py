# Question - 01
#what is user defined function.
#write a function to accept two numnbers and return their multiplication.

# Answer : 

#User function is created by the programmer using def keyword.

def Addition(No1,No2):
    sum = No1 + No2
    return sum

def main():

    Value1 = int(input("enter first number : "))
    Value2 = int(input("enter second number : "))

    result = Addition(Value1,Value2)

    print("Addition is : ",result)

if __name__ == "__main__":
    main()

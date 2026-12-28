# write a lambda function using filter() which accepts a list of strings and return list of
# strings having length greater than 5.

len_str  = lambda A : len(A) > 5

def main():
    Data = []
    Size = int(input("No of strings : "))
    print("enter strings : ")

    for i in range(Size):
        name = str(input())
        Data.append(name)

    result = list(filter(len_str,Data))
    print("String list having length grater than 5 : ",result)

if __name__ == "__main__":
    main()

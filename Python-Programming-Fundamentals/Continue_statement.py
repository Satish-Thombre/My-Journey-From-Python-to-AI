# With the continue statement we can stop the current iteration, 
# and continue with the next:

# i.e Skip the current Iteration.

for i in range(2,20):
    if (i % 2 == 0):
        continue
    print(i)

# output : 3 5 7 9 11 13 15 17 19

for i in range(1,6):
    if (i == 4):
        continue
    print(i)

# output : 1 2 3 5 6

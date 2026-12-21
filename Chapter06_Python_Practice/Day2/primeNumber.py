new = int(input("enter a number"))
if new<1:
    print("not prime")
else:
    for i in range (2, new):
        if new % i == 0:
            print("not prime")
            break
        else:
            print("prime number")
year = int(input("Enter an year"))
if year % 4 == 0:
    print("Leap year")
elif year % 400 == 0:
    print("Leap Year")
else:
    print("Not a Leap Year")
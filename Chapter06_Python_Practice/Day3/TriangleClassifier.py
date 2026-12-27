a, b, c = 3,4,5
if a==b==c :
    print("Equilateral")
elif a==b or b==c or a==c:
    print("Isosceles")
else:
    print("scalene")
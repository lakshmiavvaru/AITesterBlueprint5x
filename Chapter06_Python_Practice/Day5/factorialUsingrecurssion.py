number = 5
first =0
second=1
print(first,second,end=" ")
x =0
for i in range(number,0,-1):
    x = first+second
    print(x, end=" ")
    first=second
    second=x



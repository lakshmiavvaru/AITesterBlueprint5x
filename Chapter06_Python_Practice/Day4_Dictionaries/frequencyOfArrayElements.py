numbers = "567485729259294682"
numberlist = list(numbers)
count = {}
for number in numberlist:
    if number in count:
        count[number]+=1
    else:
        count[number] = 1

for number, i in count.items():
    print(f"{number} has repeated {i} times")
    
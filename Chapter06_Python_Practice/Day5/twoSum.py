number = [2,10,34,12,5,45,32,67]
summation = 57
for i in range(len(number)):
    for j in range (i+1, len(number)):
        if number[i]+number[j]==summation:
            print(i, j)
            print(number[i], number[j])
    


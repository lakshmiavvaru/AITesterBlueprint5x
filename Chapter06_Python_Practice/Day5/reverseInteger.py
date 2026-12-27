num =-123
rev = int(str(abs(num))[::-1])
print(-rev if num < 0 else rev)
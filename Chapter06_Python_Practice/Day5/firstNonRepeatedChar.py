nonRepeatedChar = "swiss"
count = {}

for ch in nonRepeatedChar:
    if ch in count:
        count[ch]+=1
    else:
        count[ch] = 1

for ch in nonRepeatedChar:
    if count[ch] ==1:
        print(ch)
        break
    else:
        print("no char exists")




#  for ch in nonRepeatedChar:
#     print(f"{ch} is repeated {counti} times")

# for counti in count.values():
#     if counti == 1:
#         print(f"first unrepeated character {count.}")
#     else:
#         print("no unrepeated characters")
    
# for ch in nonRepeatedChar:
#     count[ch] == count.get(ch,0)+1

# for ch in nonRepeatedChar:
#     if count[ch] ==1:
#         print(ch)
#         break
#     else:
#         print("no char exists")



sentence = "apple banana apple mango banana apple"
words=sentence.split()
count = {}

for word in words:
    if word in count:
        count[word]+=1
    else:
        count[word]=1

for inti,count in count.items():
    print(f"{word} has repeated {count} times")















# words = sentence.split()
# count = {}
# for i in words:
#     if i in count:
#         count[i] = count[i]+1
#     else:
#         count[i] = 1

# for i,count in count.items():
#     print(f"{i} repeated {count} times")

    




















# words = sentence.split()
# word_counts = {}
# for word in words:
#     if word in word_counts:
#         word_counts[word]+= 1
#     else:
#         word_counts[word] = 1 
# for word, count in word_counts.items():
#     print(f"{word} has {count} times")  


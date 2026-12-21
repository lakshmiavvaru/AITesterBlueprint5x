word = input("Enter any Word")
Words = list(word)
vowel_count = 0
consonant_count = 0
for word in Words:
    if word =="a" or word == "e" or word == "i" or word == "o" or word == "u":
        print(f"{word} is a Vowel")
        vowel_count+=1
    else:
        print(f"{word} is not a Vowel")
        consonant_count+=1
print(f"vowel_count = {vowel_count},consonant_count = {consonant_count}" )
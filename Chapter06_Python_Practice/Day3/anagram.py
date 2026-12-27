#find out if 2 strings have same letters
String1 = input("Enter string1")
String2 = input("Enter String2")
list1 = sorted(String1.lower())
list2 = sorted(String2.lower())
if len(String1) == len(String2) and list1 == list2:
    print(f"{String1} and {String2} are anagrams")
else:
    print(f"{String1} and {String2} are not anagrams")
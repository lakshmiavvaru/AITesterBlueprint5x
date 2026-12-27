book ={
    "title":"I dont give up",
    "author": "Lakshmi",
    "pages":25
    }
for i in book:
    print(i)
for i in book.values():
    print(i)
for i in book.items():
    print(i)
print(book["title"])
print(book.get("pages",0))
del book["author"]
book["finished"] = True

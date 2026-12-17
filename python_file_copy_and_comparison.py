import os
f=open("notes.txt","r")
data=f.read()
f.close()
f=open("notes_copy.txt","w")
f.write(data)
f.close()
original=open("notes.txt","r").read()
copied=open("notes_copy.txt","r").read()
if original==copied:
    print("both files havethe same content")
else:
    print("the files are different")
print("\n      source file           ")
print(original)
print("\n      copied file           ")
print(copied)
print("size of source file : ",os.path.getsize("notes.txt"),"bytes")
print("size of copied file : ",os.path.getsize("notes_copy.txt"),"bytes")

#creat a file & write 
f=open("notes.txt","w")
f.write(input("enter a line to write :")+"\n")
f.close

#apend
f=open("notes.txt","a")
f.write(input("enter a line to write :")+"\n")
f.close

f=open("notes.txt","r")
content = f.read()
f.close()
print("\n---file content")
print(content)

print("Number of characters :",len(content))
print("Number of words :",len(content.split()))
print("Number of lines :",len(content.splitlines()))

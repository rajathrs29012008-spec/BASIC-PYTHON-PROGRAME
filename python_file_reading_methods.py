#read 
f=open("notes.txt","r")
print("using read ():")
print(f.read())
f.close()
#readlines()
f=open("notes.txt","r")
print("using readline ():")
print(f.readline())
f.close()
#readlies()
#readlines()
f=open("notes.txt","r")
print("using readlines ():")
print(f.readlines())
f.close()

#dispy
f=open("notes.txt","r")
print("\nline by line with numbers ")
line_no = 1
for line in f:
    print(line_no,":",line.strip())
    line_no = line_no+1
f.close

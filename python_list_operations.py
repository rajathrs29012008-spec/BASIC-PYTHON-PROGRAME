#list insert,delete,sort&reverse 
print("---LIST---")
num=[0,40,20,50,30]
print("orginal list :" ,num)

num.insert(2,99) 
print("After insert       : ",num)
num.remove(50)
print("After deletion     : ",num)
num.sort()
print("sorted ascending   : ",num)
num.reverse()
print("reversed           : ",num)

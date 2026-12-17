n=int(input("how many integers?"))
values=[]
for i in range(n):
    values.append(int(input("enter integer : ")))
numbers=tuple(values)
print("Tuple  : ",numbers)
print("maximum value : ",max(numbers))
print("minimum value : ",min(numbers))
item=int(input("enter a value to count : "))
print("count  : ",numbers.count(item))
item2=int(input("enter thevalue to find index : "))
print("index  :  ",numbers.index(item2))

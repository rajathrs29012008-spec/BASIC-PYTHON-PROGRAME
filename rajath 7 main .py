import mymath

#1factorial of a number
print("factorial")
a=int(input("Enter a number to get factorial :- "))
fact = 1
for i in range (2,a+1):
    fact =fact*i
print(f"the factorial of {a} is :- {fact} ")

#2to calculate the simple interest
print("simple interest")
pri=float(input("Enter the principal amount :- "))
time=float(input("Enter the time period :- "))
rate=float(input("Enter the rate of interest :- "))
si=(pri*rate*time)/100
print(f"the simple interest is :- {si} ")

#3 using lambda 1

print("square")
num = float(input("enter a number to get square :- "))
sq = lambda num: num**2
print(f"the square of {num} is :- {sq(num)} ")

#4 using math module
print ("using math module")
num1 = float(input("enter a number to perform arthematic operation :- "))
num2 = float(input("enter another number to perform arthematic operation :- "))
print("arthematic operations")
mymath.sum(num1,num2)
mymath.sub(num1,num2)
mymath.mul(num1,num2)
mymath.div(num1,num2)

a=float(input("give a number A       : "))
b=float(input("give aonther number B : "))

c= a+b #addition
d= a*b #multiplication
e = a/b #division
f = a//b #floar division 
g = a%b #modulus 
h = a**b #exponential

print("\n     ARTHEMATIC OPRETION        ")

print("Adition of "+str(a)+" and "+str(b)+" is                    : ",'%.2f' %c)
print("multiplication of "+str(a)+" and "+str(b)+" is             : ",'%.2f' %d)
print("divison of "+str(a)+" and "+str(b)+" is                    : ",'%.2f' %e)
print("floar divison of "+str(a)+" and "+str(b)+" is              : ",'%.2f' %f)
print("riminder of "+str(a)+" divided "+str(b)+" is               : ",'%.2f' %g)
print(" "+str(a)+" exponential / power of "+str(b)+" is           : ",'%.2f' %h)

print("\n")

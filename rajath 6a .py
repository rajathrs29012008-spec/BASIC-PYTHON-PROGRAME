a=float(input("enter the marks of subject A :- "))
b=float(input("enter the marks of subject B :- "))
c=float(input("enter the marks of subject c :- "))
d=float(input("enter the marks of subject D :- "))
e= (a+b+c+d)
f=e/4
print(f"the total marks obtained is   :- {e}")
print(f"the average marks obtained is :- {f}")
if f>=75:
    print("grade is A . Congragulation!")
elif f>=60 and f<75:
    print(" grade is B .") 
elif f>=50 and f<60 :
    print(" grade is C . ")  
elif  f>=40 and f<50 :
    print(" grade is D . ")   
else  :
    print(" FAILED , Better luck next time.")    

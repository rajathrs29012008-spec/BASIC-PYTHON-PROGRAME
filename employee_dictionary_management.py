employees={101:'anil',102:'bhavya',103:'chetan'}
print("initial : ",employees)
employees[104]='deepa'
print("after add : ",employees)
employees[102]='bhavya rao'
print("after update : ",employees)
del employees[101]
print("after delete : ",employees)
eid=int(input("enter employee id to search : "))
if eid in employees:
    print("employee found : ",employees[eid])
else:
    print("employee id not found")

#dictionary 
students = {"4MT24EC001" : "Rahul" ,"4MT24EC002" : "Divya"}
print("nitial dictionary :",students)
students["4MT24EC003"] = "Arjun"
print("After adding   :",students)
students["4MT24EC001"]="Rahul Kumar" 
print("After updating   :",students)
del students ["4MT24EC002"]
print("After deleting   :",students)
print("ALL USNs(Keys)   :",list(students.keys()))
print("ALL Names(Values)   :",list(students.values()))

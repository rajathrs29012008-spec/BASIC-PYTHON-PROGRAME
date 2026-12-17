name = input("your name: ")
usn  = input("Usn_number:" )
m_1  = int(input("marks of c1: "))  #MARKS OF COURSE 1
m_2  = int(input("marks of c2: "))  # MARKS OF COURSE 2
m_3  =int(input("marks of c3:"))    # MARKS OF COURSE 3
total = (m_1+m_2+m_3)
avg   = int(total/3)

print("\n---------student--detils-----")
print("NAME        :",name)
print("usn         :",usn)
print("TOTAL MARKS :",total)
print("AVRAGE MARKS:",avg)

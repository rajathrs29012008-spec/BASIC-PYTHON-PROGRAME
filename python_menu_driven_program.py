
while True : 
    print("     MENU     ")
    print("1) Check wether the number is ODD or EVEN .")
    print("2) Check the largest of 3 number .")
    print("3) Multiplication Table .")
    print("4) Find all prime number in th range .")
    print("5) Exit the program.")
    choice = int(input("Enter your choice :- "))
    if choice == 1:
        n=int(input("Enter a number to check wether it is odd or even :- "))
        if n%2==0:
            print(f" {n} is even")
        else:
            print(f" {n} is odd")    
    elif choice == 2:
        a=int(input("Enter the 1st number :- "))
        b=int(input("Enter the 2nd number :- "))
        c=int(input("Enter the 3rd number :- "))
        if a>b and a>c:
            print(f"{a} is the largest among {a},{b},{c}.")
        elif b>a and b>c:
            print(f"{b} is the largest among {a},{b},{c}.")
        elif c>a and c>b:
            print(f"{c} is the largest among {a},{b},{c}.")
    elif choice == 3:
        a=int(input("Enter a number to get its multipliction table :- "))
        i=1 
        c=1
        for i in range (1,11):
            c=a*i
            print(f"{a}x{i}={c}")
    elif choice == 4:
        a=int(input("Enter a starting to get prime numbers  :- "))
        b=int(input("Enter a ending to get prime numbers  :- "))
        
        for i in range(a,b+1):
            for j in range(2,i):
                if i%j==0:
                    break
            else:
                    print(f"the prime number is :- {i}  ")                
    elif choice == 5:
        print("Exiting the MENU . Thankyou!")
        break           
    else :
        print("invalid enter choice between 1 & 5")
    print ("thank you ")  

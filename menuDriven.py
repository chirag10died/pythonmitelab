while True:
    print("\n===========MENU========== ")
    print("\n 1. Check even or odd \n 2. Largest of three number \n 3. multiplication table \n 4. Prime numbers in a range \n 5. Exit")
    choice=int(input("Enter your choice (1-5):"))
    
    
    if choice == 1:
        n=int(input("Enter a number:"))
        if n% 2==0:
            print(n,"is Even")
        else:
            print(n,"is Odd") 
    
    elif choice ==2:
        a=float(input("Enter the first number:"))
        b=float(input("Enter the second number:"))
        c=float(input("Enter the third number:"))
        if a>= b and a>=c:
            largest=a
        elif b>=a and b>=c:
            largest=b
        else:
            largest=c
        print(f"The largest number is {largest}")
    
    elif choice==3:
        n=int(input("Enter a number:"))
        for i in range(1,11):
            print(n,"X",i,"=",n*i)
            
    elif choice==4:
        start=int(input("Enter the start value:"))
        end=int(input("Enter the end value:"))
        print("Prime number between",start,"and",end,":")
        for num in range(start,end+1):
            if num<2:
                continue
            is_prime = True
            for i in range(2,num):
                if num%i==0:
                    is_prime=False
                    break
            if is_prime==True:
                print(num,end=" ")
        print()
    elif choice==5:
        print("Exiting the program. Thank You!")
        break
    else:
        print("Invalid choice,please enter 1-5 .")
        
        
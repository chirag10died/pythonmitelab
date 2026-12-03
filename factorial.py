n=int(input("Entere the number:"))
for i in range(1,11):
    print(n,"X",i,"=",n*i)
n=int(input("Enter the number:"))
fact=1

for i in range(1,n+i):
    fact-fact*i
print("factorial of",n,"is",fact)
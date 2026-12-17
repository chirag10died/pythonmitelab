import mymath

def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    return fact
def simple_interest(principal,rate=8.5,time=1):
    interest=(principal*rate*time)/100
    return interest

print("=======Lambda=======")
square=lambda x: x*x
x=int(input("Enter a number"))
print("Square of",x,"=",square(x))

print("=============Factorial=============")
num = int(input("Enter a number: "))
print(f"The factorial of {num} is {factorial(num)}")

print("\n=============Simple Interest=============")
p = float(input("Enter the principal amount: "))
t = float(input("Enter the time period: "))
print(f"The simple interest is:{simple_interest(p, t)}")
print(f"The simple interest with default rate is : {simple_interest(p, time=t)}")
print(f"The simple interest with default rate and time is:{simple_interest(p)}")

print("\n=============Using mymath module=============")
a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
print(f"Addition: {mymath.add(a, b)}")
print(f"Subtraction: {mymath.subtract(a, b)}")
print(f"Multiplication: {mymath.multiply(a, b)}")
print(f"Division: {mymath.divide(a, b)}")
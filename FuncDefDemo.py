def greet(name):
    return f"Hello, {name}!"
message = greet("chirag")
print(message)

#another example of function
def add(x,y):
    return x+y
x=int(input("Enter the first number: "))
y=int(input("Enter the second number: "))
result = add(x,y)
print(f"The sum of {x} and {y} is: {result}")
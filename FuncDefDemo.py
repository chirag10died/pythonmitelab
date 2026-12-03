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
print(f"The sum of {x} and {y} is: {result}")\


#low highest number
def minmax(numbers):
    return min(numbers), max(numbers)
low_high = minmax([3, 5, 1, 8, 2])
print(low_high)

#new definition program
def summarize(*scores,**meta):
    avg= sum(scores)/len(scores)
    return {"average": avg, "metadata": meta}
print(summarize(90, 80, 70, subject="meta", term=1))

#area and perimeter of a circle


def circle_area(radius):
    return 3.14 * radius ** 2
def circle_perimeter(radius):
    return 2 * 3.14 * radius
radius = float(input("Enter the radius of the circle: "))
area = circle_area(radius)
perimeter = circle_perimeter(radius)
print(f"The area of the circle is: {area}")
print(f"The perimeter of the circle is: {perimeter}")
print("Hello, World!...", "I am shuvo!")
print("Hello, shuvo!")

name = "shuvo"
age = 28
print(f"my name is {name} and i am {age} years old")
print(type(name), type(age))


a, b = 2, 3
print(a, b)
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)
print(a**b)

# Type Casting
a, b = 1, "4"
print(a, b)
print(type(a), type(b))


a = int(b)
print(a, b)
print(type(a), type(b))

# Input in Python
name = input("Enter your name: ")
print(f"your name is {name}")

age = input("Enter your age: ")
age = int(age)
print(f"your age is {age}")

# Write a Program to input 2 numbers & print their sum.
a = int(input("Enter a number: "))
b = int(input("Enter a number: "))
sum = a + b
print(f"The sum of {a} and {b} is {sum}")

# WAP to input side of a square & print its area.
side = int(input("Enter the side of the square: "))
area = side * side
print(f"The area of the square is {area}")

# WAP to input radius of a circle & print its area.
radius = int(input("Enter the radius of the circle: "))
area = 3.14 * radius * radius
print(f"The area of the circle is {area}")

# WAP to input 2 floating point numbers & print their average.
float1 = float(input("Enter a floating point number: "))
float2 = float(input("Enter a floating point number: "))
average = (float1 + float2) / 2
print(f"The average of {float1} and {float2} is {average}")

#  Write a program to swap any two numbers using third variable.

first = float(input("Enter the first number: "))
second = float(input("Enter the second number: "))

temporary = first
first = second
second = temporary

print("After swapping:")
print("First number:", first)
print("Second number:", second)
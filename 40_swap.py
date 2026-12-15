# Write a program to swap any three numbers without using fourth variable

num1 = int(input("Enter the first number : "))
num2 = int(input("Enter the second number : "))
num3 = int(input("Enter the third number : "))

num1, num2, num3 = num3, num2, num1

print("After swapping : ")
print("first number = ",num1)
print("second number = ",num2)
print("third number = ",num3)
# Write a program that will take a number as input and find the absolute difference between the input number and 51. 
# If the input number is greater than 51, it will return triple the absolute difference.
n = int(input("Enter a Number : "))
if n > 51 :
    result = 3*(n-51)
else :
    result = 51-n
print("Result = ",result)

# Absolute difference between input number and 51; 
# if number > 51, return triple the difference
# Sum of two values. If both values are the same, return triple their sum.
a = int(input("Enter first number :"))
b = int(input("Enter second number :"))

if a == b :
   result = 3 * (a+b)
else :
    result = a + b
print("Result = ",result)    

#Write a program to input all sides of a triangle and check whether triangle 
# is valid or not. 
a = float(input("Enter a  = "))
b = float(input("Enter b  = "))
c = float(input("Enter c  = "))
if a > 0 and b > 0 and c > 0 and a+b>c and b+c>a and a+c>a :
    print("traingle is valid")
else :
    print("traingle is not valid")    
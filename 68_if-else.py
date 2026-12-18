#Write a program to check whether the triangle is valid or not if angles are given. 
a = eval(input("Enter angle 1 :"))
b = eval(input("Enter angle 2 :"))
c = eval(input("Enter angle 3 :"))
if a > 0 and b > 0 and c > 0 and a + b + c == 180:
     print("Traingle is valid ")
else :
     print("Traingle is invalid")     
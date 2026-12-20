# Write a program to print difference between area of circle
#  but ensure that result must be positive. 
PI= 3.14159                                      
r1 = float(input("Enter radius of circle  1 : "))
r2 = float(input("Enter radius of circle 2  : "))

area1 = PI * r1 * r1        # Area of circle formula = pi * r *r
area2 = PI * r2 * r2

if area1 > area2 :
    diff = area2 - area1
else :
    diff = area2 - area1 
    print("diffrence of  areas = ",diff)      
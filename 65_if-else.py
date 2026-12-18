# Write a program to accept salary and credit score and determine loan eligibility.
salary = eval(input("Enter a salary = "))
score = eval(input("Enter a score = "))
if salary >= 25000 and score >= 700 :
       print(" Eligible for Loan ")
else :
       print("Not Eligible for Loan")       
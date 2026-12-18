# Write a program to calculate profit and loss on a transaction.
cp = float(input("Enter cost price : "))
sp = float(input("Enter selling price :"))
if sp > cp :
    print("profit =",sp-cp)
else :
    print("No profit,no loss")    

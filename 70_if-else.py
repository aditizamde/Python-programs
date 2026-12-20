# Check whether the last digit of a number is divisible by 3 or not.
n =  int(input("Enter a number : "))
last = abs(n) % 10  #abs mtlb absolute value abs() kisi bhi number ka(-) hta deta hai aur use 
                       #positive bana deta deta hai.
if last % 3 == 0:
     print("last digit",last,"is diisible by 3")
else :
     print("last digible",last,"is not divisible by 3")
     
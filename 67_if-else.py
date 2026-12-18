#Write a program to accept username and password and verify login (hardcoded values).
USER = "admin"
PASSWORD = "2548"
username = input("Enter  username : ")
password = input("Enter  Password : ")
if username == USER and password == PASSWORD :
    print("login successfully")
else :
    print("ivalid username and password ")    
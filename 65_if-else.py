# Write a program to check whether a character is an special symbol or not. 
character = input("Enter a chracter :")
if len(character) == 1 and  not character.isalnum () and not character.isspace():
    print("character is symbol")
else :
    print("charcter is not symbol")    


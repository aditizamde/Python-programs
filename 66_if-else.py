#Write a program to check whether a character is an special symbol or not. 
character = input("Enter a chracater : ")
if len(character) == 1 and not character.isalnum() and not character.isspace() :
    print("charcter is special symbol")
else :
    print("character is not special symbol")    

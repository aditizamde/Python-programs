#Write a program to check whether a character is and uppercase  so convert in lower case or lowercase so convert in uppercase char . 
character = input("Enter a character: ")

if character.isupper():
    print(character.lower())
else:
    print(character.upper())

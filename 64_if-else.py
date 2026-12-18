character = input("Enter a character: ")

if len(character) == 1 and character.isdigit():
    print("It is a digit.")
else:
    print("It is not a digit.")

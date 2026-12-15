
print("NEXT CHARACTER FINDER")

char = input("Enter a character : " )

value = ord(char)

next_value = value + 1

next_char = chr(next_value)

print("Original : ",char)
print("Next Character : " ,next_char)
word = input('Enter text: ')
newstr = ""

for char in word:
    newstr = char + newstr

print("Reversed text:", newstr)

#Any vowel becomne a G

def translate(phase):
    translation=""
    for letter in phase:
        if letter in "AEIOUaeiou":
            translation = translation +"G"
        else:
            translation = translation+letter    
    return translation 


print(translate(input("Enter a phrase = ")))
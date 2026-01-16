print("Wellcome to Password cheaker")
password = input("Enter a password : ")
score=0
if len(password)>=8:
    score+=1

if any (char.isdigit() for char in password):
    score+=1

if any (char.isupper() for char in password):
    score+=1

special_characters = "!@#$%^&*()-_+=<>?/"

if any (char in special_characters for char in password ):
    score+=1

match score:
    case 4:
        print("Strength : Very Strong 👌")
    case 3:
        print("Strength : Strong ✅")
    case 2:
        print("strength : Medium 💁‍♂️")
    case 1:
        print("Strength : Weak ✖️❌✖️") 
    case _ :
        print("Strength : Very weak ⛔🚫🛑")   

print("Thanks for using it 🫂")
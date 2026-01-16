#make function and calling it
def sayhi():
    print("\nHEY BRO")
sayhi()



#make another function 
def eu(name,age):
    print("\n Hello " + name + ", You are "+age+ " years old .")
eu("mike","32")
eu("jimmy","77")


# Multiple function call

def describe_pet(animal_type, pet_name):
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")
describe_pet('hamster', 'harry')
describe_pet('dog', 'willie')



# now,  take inputs from user in a function..

def describe_pet():
    animal_type = input("\nEnter the type of your pet: ")
    pet_name = input("Enter your pet's name: ")

    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

# Call the function
describe_pet()



#function with if else
def leap(year):
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False

year = int(input())
print(leap(year))

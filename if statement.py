# Example of a more complex if-else statement

# Get user input
age = int(input("Enter your age: "))
has_id = input("Do you have a valid ID? (yes/no): ").lower()

# Check the conditions using if-else
if age >= 18:
    if has_id == "yes":
        print("You are eligible to vote.")
    else:
        print("You need a valid ID to vote.")
else:
    print("You are not eligible to vote yet.")

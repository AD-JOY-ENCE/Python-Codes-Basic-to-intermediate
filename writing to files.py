# Open the file in append mode ('a')
with open('employ.txt', 'a') as file:
    # Append additional content to the file
    file.write("\nAdditional Information:\n")
    file.write("Experience: 5 years\n")
    file.write("Skills: Python, Java, SQL\n")

# Confirmation message
print("Additional data has been appended to employ.txt")

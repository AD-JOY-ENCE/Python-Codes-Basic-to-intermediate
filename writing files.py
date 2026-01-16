# Open the file in write mode ('w')
with open('employ.txt', 'w') as file:
    # Write content to the file
    file.write("Employee Information:\n")
    file.write("Name: John Doe\n")
    file.write("Age: 30\n")
    file.write("Position: Software Engineer\n")
    file.write("Salary: $80,000\n")

# Confirmation message
print("Data has been written to employ.txt")

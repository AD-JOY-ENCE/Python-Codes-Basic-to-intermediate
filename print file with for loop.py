employ_file = open("employ.txt", "r")
for employs in employ_file.readlines():
    print(employs)
employ_file.close()

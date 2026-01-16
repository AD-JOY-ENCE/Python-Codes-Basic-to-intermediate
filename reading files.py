#open and close a file, print information


employ_file = open("employ.txt","r")
#print(employ_file.readable())  #this just cheak file is redable or not
#print(employ_file.readline())  #this just print the indivisual line, it i use this statement 2 times it print next lines 1 times
#print(employ_file.readlines()) # print all the lines in list
#print(employ_file.readlines()[1])  # print 1st line
print(employ_file.read())

employ_file.close() 
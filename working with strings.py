print("Aovi\nnondon")
print("Aovi\"nondon")
name = "Joy dey"
print(name)

# Concatenation in Python refers to the process of combining two or more strings,
# lists, or other sequences into a single sequence. The specific method for 
# concatenating sequences depends on the type of data you are working with.

x= "Aovinondon"  # string 1
y= "good"        # string 2
print(x+ " is " +y)


# we can also use buildin functions for concatenation!!
# this / those functions are perform a specific oparations for us . 

hi = "AMI VALA NAH"
print(hi.lower())
eww = "maro mujhe"
print(eww.upper())

# cheak lower or upper case with functions
print(eww.islower())
print(eww.isupper())
print(hi.islower())
print(hi.isupper())


# we can also use 2 functions at once

print(hi.lower().islower())      # hi ke lower e convert kore then,cheak kora hoyece eta lower kina.output True or False. 

# figure out the length of string

print(len(eww))                  #len() count space as a character
 

# grab a character in string

print(eww[2])                    #printf(variable[index_number])


# index function, that tell us where a specific character/string is located in our string

print(hi.index("V"))

# replace function 

animal = "Tiger is cool!!"
print(animal.replace("Tiger","Cat"))      # replace("real string","new string")

#Add two lists together

uwu_senpai=[3,4,55,66,22,5,10]
senpai = ["oni","Chan","kawaii","gojo","geto",]
senpai.extend(uwu_senpai)
print( senpai)


#add something in list


aww=[3,4,55,66,22,5,10]
ewww = ["oni","Chan","kawaii","gojo","geto",]
ewww.append("rias")
print( ewww)



# add something middle or specific of the list

numb=[3,4,55,66,22,5,10]
car = ["oni","Chan","kawaii","gojo","geto",]
car.insert(2,"itadori")
print(car)


#remove an element

n=[3,4,55,66,22,5,10]
c = ["oni","Chan","kawaii","gojo","geto",]
c.remove("geto")
print(c)


#clear and pop
 
  # c.clear() = clear all elements
# c.pop()    = show all elements


#show index

bar = ["oni","Chan","kawaii","gojo","geto",]
print(bar.index("gojo"))


# count elements

ar = ["oni","Chan","kawaii","gojo","gojo","geto",]
print(ar.count("gojo"))

#sort numbers
n=[3,4,55,66,22,5,10]
n.sort()
print(n)

#reverse 
j=[3,4,55,66,22,5,10]
j.reverse()
print(j)


# remove and using elements using pop statement
 
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)
popped_motorcycle = motorcycles.pop()
print(motorcycles)
print(popped_motorcycle)
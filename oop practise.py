# class adj:                             #create class 
#     def auto(self):                    #class er vitor function danale ota method hoye jai
#         print("Äovinondon Dey Joy")

# rock=adj()                             #creating objects
# rock.auto()
             

                       #oop with avengers

# class avenger:
#     def fight(self):
#         print("iron man is fighting")

#     def fight2(self):
#         print("HUlk is fighting")

# ironman =avenger()
# hulk = avenger()

# ironman.fight()
# hulk.fight2()

#                      #oop with man
# class man:
#     def eat(self):
#         print("I am eating")
#     def code(self):
#         print("I am coading")
#     def sleep(self):
#         print("i am sleeping")
# eating=man()
# coading=man()      #create object
# sleeping=man()

# eating.eat()         #method calling
# coading.code()
# sleeping.sleep()


                 #introduce hero


# class avengers:
#     def introduce (self,name):              #method defination or instance method
#         print(f" i am {name}, and i am an avenger")
    
# ironman=avengers()                           #create obj
# thor=avengers()           
# ironman.introduce('robert dj')              #method calling 
# thor.introduce("chirs hemsworth")



            # default constructor

# class avenger:
#     def __init__(self):                 #no need for method name, no need to call method
#         print("my name is joy")
    
# captain =avenger()                      # just create object.
                                         #You do not need to remember the method name.
                                         #You just create the object, and the constructor runs



             #parameterized constructor

#Each object can have unique values.
#Avoids hardcoding inside the class.
#You don't need to call a separate method to set values.
#Everything is done in one line when creating the object.
#You can immediately see what data the object holds from the constructor.


# class boy:
#     def __init__(self,name,age):
#         self.name=name                   
#         self.age=age                       #attribute assignments or instance variable assignments.
#         print(f"name is : {self.name} \n age is : {self.age}")

# bro=boy("Joy","22")               # JUST  Create object with parameters. 
    
            

             #get input from users

# class bro:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#         print(f"Name is {name} \n age is {age}")  # ei line e direct self.name ar self.age o diya jai

# x=input("enter name :")
# y=int(input("enter age :"))
# obj=bro(x,y)

              # with for loop 

# class adj:
#     def __init__(self,start):
#         self.start = start 
#         print("Value is :",start)
#         print("Even number from 1 to ",start)
#         for i in range (1,start+1):        #range(1, 10 + 1) → range(1, 11)
#             if i%2==0:
#                 print(i)

# x=int(input("Enter a value :"))
# rock=adj(x)

        #odd number
# class adj:
#     def __init__(self,valu):
#         self.valu=valu
#         print("Value is :",valu)
#         print("odd number from 1 to ",valu)
    
#         for i in range (1,valu+1):
#          if i%2==1:
#             print(i)

# x=int(input("Enter a value :"))
# rock=adj(x)



# inheritance example


# class Hero:
#     def protect(self):
#         print("Protecting the Earth!")

# class IronMan(Hero):
#     def fly(self):
#         print("Flying in the suit!")

# tony = IronMan()
# tony.protect()  # Inherited
# tony.fly()      # Own method


# Encapsulation Example

# class family:
#     def __init__(self):
#         self.__secret_fund=500


#     def get_fund(self):
#         return self.secret_fund
    
# bank= family()
# print(bank.get_fund())



       # OOP assignment

# class Person:
#     def details(self,name,age):
#         print(f"Name:{name},Age:{age}")

# obj=Person()
# obj.details("Alice","25")



# class Student:
#     def __init__(self, name, roll_no):
#         self.name = name
#         self.roll_no = roll_no

#     def display(self):
#         print(f"Name: {self.name} and Roll No: {self.roll_no}")

# obj = Student("John", 2)
# obj.display()



# class Animal:
#     def sound(self):
#         print("Animals makes diffrent sounds.")
# class Dog(Animal):
#     def sound(self):
#         print("Dog Barks!")

# a=Animal()
# b=Dog()
# a.sound()
# b.sound()
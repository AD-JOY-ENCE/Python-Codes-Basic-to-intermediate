      #Exercise 1

# class car:
#     def __init__(self,brand,model,year):
#         self.brand=brand
#         self.model=model
#         self.year=year
#         print(f"You choose {brand}. Model is {model} and Year of manufactured {year}")
    
# x=input("Enter car brand :\n")
# y=input("Enter car model :\n")
# z=int(input("Enter year of manufacture :\n"))
# rock=car(x,y,z)


     #Exercise 2

# class rectangle:
#     def __init__(self,length,width):
#         self.length=length
#         self.width=width

#     def area(self)
#         return self.length*self.width

# x = float(input("Enter the length of the rectangle: "))
# y= float(input("Enter the width of the rectangle: "))
# obj=rectangle(x,y)
# print("Area is ",obj.area())


    #Exercise 3 (Inheritance)

# class Animal:
#     def eat(self):
#         print("Animal is Eating\n")

# class Mammal(Animal):
#     def walk(self):
#         print("Animal is walking\n")

# class Dog(Mammal):
#     def bark(self):
#         print("Dog is Barking\n")
#                                      #x=Animal()
#                                      #y=Mammal()  no need those 2 obj. bucause it inherite
# z=Dog()
# z.eat()
# z.walk()
# z.bark()

     #Exercise 4

class Calculator:
    def add(self, a, b,c=None):
        if c is not None:                #method overloading.Accepts 2 or 3 parameters using c=None
             return a + b + c
        else:
            return a+b

class AdvancedCalculator(Calculator):
                                         # Overrides to support only 3 numbers (fixed) in this example
    def add(self, a, b, c=None,d=None):
        
        if c is not None:
            return a+b+c 
        if d is not None and c is not None:
            return a+b+c+d

obj1= Calculator()
print(obj1.add(2, 3)) 
print(obj1.add(8,2,1))        

obj2 = AdvancedCalculator()
print(obj2.add(10, 20, 30))  
print(obj2.add(1, 2, 3, 4))


  
  
   #Exercise 5


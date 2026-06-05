# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks
#
#     def display(self):
#         print("Name:", self.name)
#         print("Marks:", self.marks)
#
# s1 = Student("Omkar", 85)
# s1.display()


































# class cricket:
#     crick_president='jaishah'
#     crick_god='sachin Tendulakr'
#     crick_king='virat kohali'
#     def __init__(self,name,age,skill):
#         self.name=name
#         self.age=age
#         self.skill=skill
#     def display(self):
#         print(self.name,self.age,self.skill)
#     def chag_name(self,new_name):
#         self.name=new_name
#     def chag_age(self,new_age):
#         self.age=new_age
#     def chag_skill(self,new_skill):
#         self.skill=new_skill
# player1=cricket('virat',38,'cricketer')
# player2=cricket('rohit',39,'cricketer')
# player3=cricket('hardic',33,'cricketer')
# player1.display()
# player1.chag_name('omkar')
# player1.display()



# =========================================================================================================?
'''1=INHERITENCE----inheritence means inherite the properties one class to another class'''





# class Animal:
#     def eat(self):
#         print('animal eats the food')
# class Dog(Animal):
#     def bark(self):
#
#         print('dogs are barking')
# d=Dog()
# d.eat()
# d.bark()


'''here we create a object of Dog class we can acces object of both class with the help of 
Dog object '''

# ==========================================================================================================
'''2=ABSTRACTION--abstraction means hiding the essential details to the end user 
and show the necessary part'''


# from abc import ABC, abstractmethod
#
# class Vehicle(ABC):        # Abstract class
#     @abstractmethod
#     def start(self):       # Abstract method
#         pass
#
# class Car(Vehicle):        # Child class
#     def start(self):
#         print("Car starts with a key")
#
# class Bike(Vehicle):       # Another child class
#     def start(self):
#         print("Bike starts with a self-start button")
#
# c = Car()
# c.start()
#
# b = Bike()
# b.start()

'''You cannot create an object of an abstract class.

❌ Not allowed:

v = Vehicle()

Because Vehicle contains an abstract method.'''


# ==========================================================================================





'''ENCAPSULATION---encapsulation means wrapping the data or method into one class
and restricting to direct access to the data
 it is use to protect the data from outside access'''




# class Bankaccount:
#     def __init__(self,balance):
#         self.__balance=balance  #private variable
#     def deposite(self,amount):
#         self.__balance+=amount
#     def show_balance(self):
#         print('Balance:=',self.__balance)
# acc=Bankaccount(1000)
# acc.deposite(500)
# acc.show_balance()




'''❌ Not allowed (direct access):
acc.__balance() because it is a private '''



# ============================================================================================
'''POLYMORPHISM--polymorphism means many ways in the oops the same method name can 
perform different task depending on the task'''


class Bird:
    def move(self):
        print("Bird flies")

class Fish:
    def move(self):
        print("Fish swims")

b = Bird()
f = Fish()

b.move()
f.move()



'''type of polymorphism
1-overloading
2-overriding

1-overloading--same method diffirent parameter'''



# class Calculator:
#     def add(self,a,b):
#         return a+b
# num=Calculator()
# print(num.add(10,2))
# num2=Calculator
# print(num2.add(0,45,45))




'''overrinding---'''

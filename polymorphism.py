# class Dog:
#     def sound(self):
#         return 'bark'
# class Cat:
#     def sound(self):
#         return 'meow'
# dog=Dog()
# cat=Cat()
# print(cat.sound())
# print(dog.sound())

# here both classes have same method name which is sound

# class Animal:
#     def speak(self):
#         return 'some sou'
# class Dog(Animal):
#     def speak(self):
#         return 'bark'
# class Cat(Animal):
#     def speak(self):
#         return 'meow'
# animal=[Dog(),Cat(),Animal()]
# for a in animal:
#     print(a.speak())

'''method overloding'''
# def add(a,b):
#     print(a+b)
# def add(a,b,c):
#     print(a+b+c)
# add(1,2)
# add(1,2,3)

'''monkey fatching--coping the function name to a dummy variable for execution'''
# def add(a,b):
#     print(a+b)
# dumb=add
# def add(a,b,c):
#     print(a+b+c)
# dumb(10,20)
# add(10,20,30)

'''operator overloding'''

# class Arithmatic:
#     def __init__(self,a):
#         self.a=a
#     def __add__(self,other):
#         return self.a+other.a
#     def __sub__(self, other):
#         return self.a-other.a
# obj1=Arithmatic(50)
# obj2=Arithmatic(30)
# print(obj1+obj2)
# print(obj1-obj2)



'''inheritance single'''
# class A:
#     print('hii')
# class B(A):
#     print('hello')
# obj=B()


'''malti lavel'''
# class A:
#     print('hii')
# class B(A):
#     print('hello')
# class C(B):
#     print('laxuuuuu')
# obj=C()
#class a me add,similar sub, power coll karenge obj+cls





'''abstraction'''
# # a.m
# def ab(a):
#     pass

#a.c
# def syx(a,b):
#     print('hiii')
# def mno(args):
#     print('bye')
# def abc(args):
#     pass
#







#abstract  class
# from abc import ABC,abstractmethod
# class Animal(ABC):
#     @abstractmethod
#     def sound(self):
#         pass
# class Dog(Animal):
#     def sound(self):
#         return 'bow,boww'
# class Cat(Animal):
#     def sound(self):
#         return 'meow'
# class Suchi(Animal):
#     def sound(self):
#         return 'chhi chhiiiii'
#
# obj1=Dog()
# obj2=Cat()
# obj3=Suchi()
# print(obj1.sound())
# print(obj2.sound())
# print(obj3.sound())



#INCAPSULATION
#
# from abc import ABC,abstractmethod
# class Animal(ABC):
#     @abstractmethod
#     def _sound(self):
#         pass
# class Dog(Animal):
#     def _sound(self):
#         return 'bow,boww'
# class Cat(Animal):
#     def _sound(self):
#         return 'meow'
# class Suchi(Animal):
#     def _sound(self):
#         return 'chhi chhiiiii'
#
# obj1=Dog()
# obj2=Cat()
# obj3=Suchi()
# print(obj1._sound())
# print(obj2._sound())
# print(obj3._sound())

#private

# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.__marks=marks
#     def display(self):
#         print(self.name,self.__marks)
# obj1=Student('omkar',98)
# print(obj1.name)
# print(obj1.__marks)


# from abc import ABC, abstractmethod
#
# # Abstract class
# class Vehicle(ABC):
#
#     @abstractmethod
#     def start(self):
#         pass
#
#     @abstractmethod
#     def stop(self):
#         pass


#
# from abc import ABC,abstractmethod
# class Computer(ABC):
#     @abstractmethod
#     def process(self):
#      pass
# class Laptop(Computer):
#     def process(self):
#         print('its running')
#
#
# com1=Laptop()
# com1.process()
# com=Computer()
# com.process()
# ===============================================================================================
# class dog:
#     def sound(self):
#         print('barking')
# class cat:
#     def sound(self):
#         print('maaaw')
# c=dog()
# d=cat()
# c.sound()
# d.sound()







'''Method Overriding Example'''
# class parent:
#     def show(self):
#         print('this is a parent class')
# class child(parent):
#     def show(self):
#         print('this is a child class')
# d=child()  #here child clss ovverride on parent class
# d.show()








'''method of overloading example'''

'''एक ही method का नाम same होता है, लेकिन arguments अलग-अलग होते हैं।

Python directly method overloading support नहीं करता like Java,
लेकिन default arguments से achieve कर सकते हैं।'''

# class demo:
#     def add(self,a,b=0,c=0):
#         print(a+b+c)
# a=demo()
# a.add(10,20)
# a.add(10,23,45)









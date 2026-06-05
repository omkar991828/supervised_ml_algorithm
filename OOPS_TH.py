                                                #CALSS AND OBJECT IN PYTHON

'''CLASS IS A BLUEPRINT FOR CREATING OBJECT  FOR EXAMPLE'''
                                                # from symtable import Class

                                                #creating class
# class Student:
#     name='karan'
#
# #creating object it is also called instance in programming language
# s1=Student()
# print(s1)
# print(s1.name)





'''example 2 if we want make cars in blue color'''
# clss



# class Car:
#     color='blue'
#     brand='lamborgini'
# # object now create a car
# car1=Car()
# print(car1.color)
# print(car1.brand)








# ----------------------------------------------------------------------------------------------------------------------

'''CONSTRUSTER or __init--()-----all classes have a function called __init__(), which is always execute when
the class is being initiated'''

# class Student:

#     def __init__(self,name,marks):#without self not possible we can change this word like we write abcd etc
#         self.name=name
#         self.marks=marks
#         print("adding student for database...")
# s1=Student('karan',90)
# print(s1.name,s1.marks)
# s2=Student('aman',80)
# print(s2.name,s2.marks)





# class Lib:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
# s1=Lib('omkar',45)
# print(s1.name,s1.age)

# above constructor is default constructor()




# ------------------------------------------------------------------------------------------
'''class and instance (object) attribute'''
#here name and marks is instance or object attribute because every name and marks are different
# we denoted by self.attribute name


#but collage name of every student is same so it is also called class attribute
#it will consider out side of the function for example

# class Student:
#     collage_name='APJ university'#this is class attribute
#
#     def __init__(self,name,marks):#without self not possible we can change this word like we write abcd etc
#         self.name=name#these are instance attribute
#         self.marks=marks
#         print("adding student for database...")
# s1=Student('karan',90)
# print(s1.name,s1.marks,s1.collage_name)
# s2=Student('aman',80)
# print(s2.name,s2.marks,s2.collage_name)




#when name attribute present in class and instance attribute so instance attribute is print it's higher priority

# ------------------------------------------------------------------------------------------




# class Student:
#     name="omkar yadav"
#     std="11th"
#     roll_no="12"
#     sub_name="java"
# student1=Student()
# print(student1.name,student1.std,student1.roll_no,student1.sub_name)

#
# class Car:
#     def __init__(self,name,brand,color):
#         self.name=name
#         self.brand=brand
#         self.color=color
# car1=Car('lamborgini','lamb','blue')
# print(car1.name,car1.brand,car1.color)










#
# class School:
#     sh_name='omkar'
#
# obj1=School()
# print(obj1.sh_name)
# print(School.sh_name)





# class Product:
#     def __init__(self,pid,name,price,qty):
#         self.pid=pid
#         self.name=name
#         self.price=price
#         self.qty=qty
# product1=Product(int(input('enter the product number:')),input('enter the project name:'),
#                  int(input('enter the product price:')),int(input('enter the product quantity')))
# print(product1.pid,product1.name,product1.price,product1.qty)
#
# product1.name=input('enter the product name1')
# print(product1.name)



# class Student:
# std1=Student()


# class School:
#     sch_name='qspider'
#     sch_adr='vasai'
#     sch_adr='lucknow'
# std1=School()
# std2=School()
# std1.sch_adr='dadar'
# print(std1.sch_adr)
# print(School.sch_adr)
# School.sch_adr='thane'
# print(School.sch_adr)
# print(std1.sch_adr)
# std1.name='aman'
# print(School.sch_name)
# print(std1.sch_name)
# print(std1.name)
# print(School.sch_adr)
# print(School.sch_adr)
# print(std1.sch_adr)




#
# class Bank:
#     b_name='union'
#     b_adr='vasai'
#     b_emp=11
# cust1=Bank()
# cust1.name='aman'
# cust1.adr='dadar'
# cust1.age=23
# cust2=Bank
# cust2.name='ajay'
# cust2.adr='thane'
# cust2.age=25
# cust3=Bank
# cust3.name='ayush'
# cust3.adr='goa'
# cust3.age=24
# print(Bank.b_name) # fetching old class name
# Bank.b_name='panjab national bank'  #new class name
# print(Bank.b_name)    #fetching new class name
# print(cust1.name) # fetching old cust1 name
# cust1.name='anil'  #new cust1 name
# print(cust1.name)  #fetiching updated cust1 name
# print(cust2.adr)  #fetching old cust2 address
# cust2.adr='mumbai'  #new cust2 address
# print(cust2.adr)  # fetching updated cust2 adr
# print(cust3.age)  #fetching old cust3 age
# cust3.age=90  #new cust3 age
# print(cust3.age) #fetching updated cust3 age







# class Student:
#     collage_name='APJ university'#this is class attribute

#     def __init__(self,name,marks):#without self not possible we can change this word like we write abcd etc
#         self.name=name#these are instance attribute
#         self.marks=marks
#         print("adding student for database...")
# s1=Student(input('enter the name:'),int(input('enter the marks:')))
# print(s1.name,s1.marks,s1.collage_name)
# s2=Student('aman',80)
# print(s2.name,s2.marks,s2.collage_name)


# class Bank:
#     b_name='SBI'
#     b_adr='vasai(W)'
#     def __init__(self,name,age):
#
#             self.name=name
#             self.age=age
# cust1=Bank(input('enter the name:'),int(input('enter the age')))
# print(cust1.name,cust1.age)


#
# class Bank:
#     b_name='union'
#     b_adr='vasai'
#     b_emp=11
# cust1=Bank()
# cust1.name='aman'
# cust1.adr='dadar'
# cust1.age=23
# cust1.marks=90
# cust2=Bank()
# cust2.name='ajay'
# cust2.adr='thane'
# cust2.age=25
# cust2.marks=90
# cust3=Bank()
# cust3.name='amal'
# cust3.adr='pakistan'
# cust3.age=24
# cust3.marks=90
# cust4=Bank()
# cust4.name='ayush'
# cust4.adr='pakistan'
# cust4.age=24
# cust4.marks=90
# cust5=Bank()
# cust5.name='ayu'
# cust5.adr='pakistan'
# cust5.age=24
# cust5.marks=90
# print(cust1.name,cust1.age,cust1.adr)



'''using function'''
# class Bank:
#     bank_name='sbi'
#     bank_adr='bandra'
#     def details(obj,name,age,account,deposite):
#         obj.name=name
#         obj.age=age
#         obj.account=account
#         obj.deposite=deposite
# cust1=Bank()
# cust2=Bank()
# cust1.details('rajani',22,'saving',1000)
#
#
# print(cust1.name)
# cust2.details('omkar',22,'saving',56789876578)
# print(cust2.name,cust2.age)




'''second way'''
#
# class Bank:
#     bank_name='sbi'
#     bank_adr='bandra'
# def details(obj,name,age,account,deposite):
#         obj.name=name
#         obj.age=age
#         obj.account=account
#         obj.deposite=deposite
# cust1=Bank()
# cust2=Bank()
# details(cust1,'rajani',22,'saving',1000)
#
# print(cust1.name)
# details(cust2,'omkar',22,'saving',56789876578)
# print(cust2.name,cust2.age)
#

# class Bank:
#     bank_name='sbi'
#     bank_adr='bandra'
# def details(obj,name,age,account,deposite):
#         obj.name=name
#         obj.age=age
#         obj.account=account
#         obj.deposite=deposite
# cust1=Bank('rajani',22,'saving',1000)
# cust2=Bank('omkar',22,'saving',56789876578)

#
#
# print(cust1.name)
#
# print(cust2.name,cust2.age)

'''produce error so we use constroctor'''
#
# class A:
#     b=9
#     a=5
#     print(a+b)
# class B:
#     print('jii')
# class C:
#     print('uuuu')
# obj=A()





# class Parent:
#     def display(self):
#         print("This is the Parent class")
#
# class Child(Parent):
#     def show(self):
#         print("This is the Child class")
#
# obj.show()



# class Parent:
#     def func1(self):
#         print("Parent class")
#
# class Child1(Parent):
#     def func2(self):
#         print("Child1 class")
#
# class Child2(Parent):
#     def func3(self):
#         print("Child2 class")
#
# obj1 = Child1()
# obj2 = Child2()
#
# obj1.func1()
# obj2.func1()






# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

'''Object method'''



# class Cricket:
#     cric_president='jayshah'
#     cric_god='sachin tendulkar'
#     cric_birthplace='India'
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
# p1=Cricket('Virat',37,'Batsman')
# p2=Cricket('Rohit',38,'Batsman')
# p1.display()
# p2.display()
# p1.chag_name('Dhoni')
# p1.display()
# p2.chag_name('Surya')
# p2.display()










#
# class Cricket:
#     cric_god='sachin Tendulkar'
#     cric_president='jayshah'
#     cric_loc='india'
#     def __init__(self,name,age,skill):
#         self.name=name
#         self.age=age
#         self.skill=skill
#     def display(self):
#         print(self.name,self.age,self.skill)
#     def chg_name(self,new_name):
#         self.name=new_name
#     def chag_age(self,new_age):
#         self.age=new_age
#     def chag_skill(self,new_skill):
#         self.skill=new_skill
#     @classmethod
#     def display_cls(cls):
#         print(cls.cric_god,cls.cric_president,cls.cric_loc)
#     @classmethod
#     def chag_god(cls,new_god):
#         cls.cric_god=new_god
#     @classmethod
#     def chag_president(cls,new_president):
#         cls.cric_president=new_president
#     @classmethod
#     def chag_loc(cls,new_loc):
#         cls.cric_loc=new_loc
# p1=Cricket('virat',38,'batsman')
# p2=Cricket('rohit',37,'batsman')
# p1.display()
# p2.display()
# p1.chg_name('bumrah')
# p1.chag_skill('bowler')
# p1.chag_age(38)
# p1.display()
# Cricket.display_cls()
# Cricket.chag_god('virat')
# Cricket.display_cls()



























'''class method'''

# class Cricket:
#     cric_president='jayshah'
#     cric_god='sachin tendulkar'
#     cric_birthplace='India'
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
#     @classmethod
#     def display_cls(cls):
#         print(cls.cric_president,cls.cric_god,cls.cric_birthplace)
#     @classmethod
#     def chag_president(cls,new_president):
#         cls.cric_president=new_president
#     @classmethod
#     def chag_god(cls,new_god):
#         cls.cric_god=new_god
#     @classmethod
#     def chag_birthplace(cls,new_birthplace):
#         cls.cric_birthplace=new_birthplace
# p1=Cricket('Virat',37,'Batsman')
# Cricket.display_cls()
# Cricket.chag_god('Virat')
# Cricket.display_cls()
# Cricket.chag_birthplace('england')
# Cricket.display_cls()
# Cricket.chag_president('Gambhir')
# Cricket.display_cls()



# class Library:
#     lib_name='success point'
#     lib_loc='vasai'
#     lib_grading='A+'
#     lib_owner='aman'
#     def __init__(self,name,clg_name,age,issued):
#         self.name=name
#         self.clg_name=clg_name
#         self.age=age
#         self.issued=issued
#     def display_obj(self):
#         print(self.name,self.clg_name,self.age,self.issued)
#     def chag_name(self,new_name):
#         self.name=new_name
#     def chag_clg_name(self,new_clg):
#         self.clg_name=new_clg
#     def chag_age(self,new_age):
#         self.age=new_age
#     def chag_issued(self,new_issued):
#         self.issued=new_issued
#     @classmethod
#     def display_cls(cls):
#         print(cls.lib_name,cls.lib_loc,cls.lib_grading,cls.lib_owner)
#     @classmethod
#     def chag_lib_name(cls,new_lib_name):
#         cls.lib_name=new_lib_name
#     @classmethod
#     def chag_lib_loc(cls,new_lib_loc):
#         cls.lib_loc=new_lib_loc
#     @classmethod
#     def chag_lib_gradingI(cls,new_lib_grading):
#         cls.lib_grading=new_lib_grading
#     @classmethod
#     def chag_lib_owner(cls,new_lib_owner):
#         cls.lib_owner=new_lib_owner
# s1=Library('aman','B.H.U',22,'01-12-2025')
# s2=Library('ajay','V.I.C',23,'01-05-2025')
# s3=Library('omkar','JAIPURIYA',34,'09-06-2025')
# s1.display_obj()
# s2.display_obj()
# s3.display_obj()
# Library.display_cls()
# print('~~~~~~~changing class properties~~~~~~~~~')
# Library.lib_name=('paramount')
# Library.display_cls()
# Library.lib_loc=('nallasopara')
# Library.display_cls()
# Library.lib_owner=('anil')
# Library.display_cls()
# print('~~~~~~~~`THANKYOU~~~~~~~~~~~')
# print('~~~~~~~`now changing the object properties')
# s1.name=('gaurav')
# s1.display_obj()
# s2.clg_name=('')









class library:
    lib_name='arya'
    lib_loc='dhaniv bag'
    lib_seat=60
    def __init__(self,std_name,std_age,std_phone):
        self.std_name=std_name
        self.std_age=std_age
        self.std_phone=std_phone
    def display(self):
        print(self.std_name,self.std_age,self.std_phone)
    def chag_name(self,new_name):
        self.std_name=new_name
    def chag_age(self,new_age):
        self.std_age=new_age
    def chag_phone(self,new_phone):
        self.std_phone=new_phone
    @classmethod
    def display_cls(cls):
        print(cls.lib_name,cls.lib_loc,cls.lib_seat)
    @classmethod
    def chag_lib_name(cls,new_lib_name):
        cls.lib_name=new_lib_name
    @classmethod
    def chag_lib_loc(cls,new_lib_loc):
        cls.lib_loc=new_lib_loc
    @classmethod
    def chag_lib_seat(cls,new_lib_seat):
        cls.lib_seat=new_lib_seat
s1=library('rohan',45,3434343)
s1.display()
s1.chag_name('rohit')
s1.chag_age(78)
s1.chag_phone(9918284581)
s1.display()
library.display_cls()
library.chag_lib_name('digital')
library.chag_lib_loc('vasai')
library.chag_lib_seat(90)
library.display_cls()








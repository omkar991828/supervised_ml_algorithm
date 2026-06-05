# class Cricket:
#     cricket_place='india'
#     cricket_board='BCCI'
#     cricket_head='ICC'
#     def __init__(self,name,score,age,jesno):
#         self.name=name
#         self.score=score
#         self.age=age
#         self.jesno=jesno
#     def display(self):
#         print(self.name,self.score,self.age,self.jesno)
# crick1=Cricket('virat',28000,37,18)
# crick2=Cricket('rohit',56765,38,45)
# crick1.display()
# crick2.display()

'''if we want to change details then'''
from tkinter.font import names

# class Cricket:
#     cricket_place='india'
#     cricket_board='BCCI'
#     cricket_head='ICC'
#     def __init__(self,name,score,age,jesno):
#         self.name=name
#         self.score=score
#         self.age=age
#         self.jesno=jesno
#     def display(self):
#         print(self.name,self.score,self.age,self.jesno)
#     def chg_name(self,new):
#         self.name=new
#     def chg_score(self,new):
#         self.score=new
#     def chg_age(self,new):
#         self.age=new
#     def chg_jesno(self,new):
#         self.jesno=new
# crick1=Cricket('virat',28000,37,18)
# crick2=Cricket('rohit',56765,38,45)
# crick1.display()
# crick2.display()
# '''now modification'''
# crick1.chg_name('rishabh')
# crick1.display()
# crick2.chg_age(50)
# crick2.display()



# class Bank:
#     b_name='union'
#     b_adr='vasai'
#     b_emp=11
#     def __init__(self,name,adr,age):
#         self.name=name
#         self.adr=adr
#         self.age=age
#     def display(self):
#         print(self.name,self.adr,self.age)
#     def chg_name(self,new):
#         self.name=new
#     def chg_adr(self,new):
#         self.adr=new
#     def chg_age(self,new):
#         self.age=new
# cust1=Bank('rohan','vasai',40)
# cust1.display()
# cust1.chg_name('rohit')
# cust1.display()
# cust2=Bank('ajay','mumbai',50)
# cust2.display()
# cust2.chg_name('mohan')
# cust2.display()
# cust3=Bank('anil','palghar',40)
# cust3.display()
# cust3.chg_name('aman')
# cust3.display()




'''class method'''
# class Cosmetic:
#     cos_brand='lake'
#     cos_product='lipstic'
#     cos_price=4000
#     cos_qty=4
#     def __init__(self,name,pay,bill):
#         self.name=name
#         self.pay=pay
#         self.bill=bill
#
#     def display(self):
#             print(self.name, self.pay, self.bill)
#
#     def chg_name(self, new):
#             self.name = new
#
#     def chg_pay(self, new):
#             self.pay = new
#
#     def chg_bill(self, new):
#             self.bill = new
#     @classmethod
#     def cls_display(cls):
#         print(cls.cos_brand,cls.cos_product,cls.cos_price,cls.cos_qty)
#     @classmethod
#     def chg_brand(cls,new):
#         cls.cos_brand=new
#     @classmethod
#     def chg_price(cls,new):
#         cls.cos_price=new
#     @classmethod
#     def chg_product(cls,new):
#         cls.cos_product=new
#     @classmethod
#     def chg_qty(cls,new):
#         cls.cos_qty=new
#
# cost1=Cosmetic('laxmi','online',600)
# cost1.chg_price(9000)
# cost1.cls_display()
# cost2=Cosmetic('rutvi','online',6789)
# cost2.chg_price(567878987)
# cost2.cls_display()
# cost1.chg_qty(100)
# cost1.cls_display()
# cost2.chg_price(98)
# cost2.cls_display()
# cost2.chg_brand('ponds')
# cost2.cls_display()
# cost1.chg_name('ujala')
# cost1.cls_display()
# cost1.display()





'''static method'''
# class S_name:
#     @staticmethod
#     def add(a, b):
#         print(a+b)
#     @staticmethod
#     def sub(a,b):
#         print(a-b)
# S_name.add(10,20)
# S_name.sub(10,20)


'''examples'''
# class Bank:
#     b_name='SBI'
#     b_loc='VASAI'
#     b_email='bank@email.com'
#     b_pincode=221207
#
#     def __init__(self,name,age,bal,add):
#         self.name=name
#         self.age=age
#         self.bal=bal
#         self.add=add
#     def display(self):
#         print(self.name,self.age,self.bal,self.add)
#     def chg_name(self,new):
#         self.name=new
#     def chg_age(self,new):
#         self.age=new
#     def chg_add(self,new):
#         self.add=new
#     def chg_bal(self,new):
#         self.bal=new
#     @classmethod
#     def cls_display(cls):
#         print(cls.b_name,cls.b_loc,cls.b_email,cls.b_pincode)
#     @classmethod
#     def chg_b_name(cls,new):
#         cls.b_name=new
#     @classmethod
#     def chg_b_loc(cls,new):
#         cls.b_loc=new
#     @classmethod
#     def chg_b_email(cls,new):
#         cls.b_loc=new
#     @classmethod
#     def chg_b_pincode(cls,new):
#         cls.b_pincode=new
#     def deposit(self,amt):
#
#         if amt<0:
#             print('invalid amount')
#         else:
#             self.bal=self.add(self.bal,amt)
#     def withdraw (self,amt):
#         if amt>self.bal:
#             print('insuffinciant balance')
#         else:
#             self.bal=self.sub(self.bal,amt)
#     @staticmethod
#     def add(a,b):
#         return a+b
#     @staticmethod
#     def sub(a,b):
#         return a-b
#
#
# cust1=Bank('varun',27,20000,100000)
# cust2=Bank('ajay',23,500000,109090)
# cust1.display()
# cust1.withdraw(100000678)
# cust1.cls_display()
# cust2.cls_display()




# class Bank:
#     b_name='union'
#     b_loc='mumbai'
#     b_pin=221007
#     b_email='union@gmail.com'
#     # start constructor for object
#     def __init__(self,name,age,bal):
#         self.name=name
#         self.age=age
#         self.bal=bal
#     # stat object modification proces
#     def obj_display(self):
#         print(self.name,self.age,self.bal)
#     def chg_name(self,new):
#         self.name=new
#     def chg_age(self,new):
#         self.age=new
#     def chg_bal(self,new):
#         self.bal=new
#     # start class modification process
#     @classmethod
#     def cls_display(cls):
#         print(cls.b_name,cls.b_loc,cls.b_pin,cls.b_email)
#     @classmethod
#     def chg_b_name(cls,new):
#         cls.b_name=new
#     @classmethod
#     def chg_b_loc(cls,new):
#         cls.b_loc=new
#     @classmethod
#     def chg_b_pin(cls,new):
#         cls.b_pin=new
#     @classmethod
#     def chg_b_email(cls,new):
#         cls.b_email=new
#     # now start static method
#     @staticmethod
#     def add(a,b):
#         return a+b ,a-b,a*b,a/b
#     add(4,8)
#
# cust1=Bank('omkar',21,1000000)
# # now object modification
# cust1.obj_display()
# cust1.chg_name('aman')
# cust1.obj_display()
# cust1.obj_display()
# cust1.chg_age(24)
# cust1.obj_display()
# cust1.chg_bal(45678)
# cust1.obj_display()
# #now class modification start
# cust1.cls_display()
# cust1.chg_b_name('state bank of india')
# cust1.cls_display()
# cust1.chg_b_loc('varanasi')
# cust1.cls_display()
# cust1.chg_b_pin(123423)
# cust1.cls_display()
# cust1.chg_b_email('statebank@gmail.com')
# cust1.cls_display()
# # here display static method
# print(Bank.add(20,30))












# def add():
#     a=int(input('entre the number:'))
#     b= int(input('entre the number:'))
#     print(a+b)
# add()
# add()






# def add():
#     a=int(input('enter the number:'))
#     b=int(input('enter the number:'))
#     return a+b
# z=add()
# print(z)
# print(add())



'''average'''

# def avg():
#     a = int(input('enter1'))
#     b = int(input('enter2'))
#     c = int(input('enter3'))
#     average = (a + b + c) / 3
#     print(average)
#
# avg()
# print('thankyou')
# avg()



#
# def goodDay():
#     print('good day')
# goodDay()
# goodDay()
# goodDay()





'''function with argument'''
# def goodDay(name,ending):
#     print('good day'+name,ending)
#
#
# goodDay('omkar','thankyou')
# goodDay('aman','thankyou')
# goodDay('vishal','thankyou')





'''return means---function value collect krta hai and variable ko transfar krta hai for example'''



# def goodday(name,ending):
#     print('good day' + name)
#     print(ending)
#     return 'done','ok'
# a=goodday(name="om",ending="thankyou")
# print(a)





# def avg():
#     a = int(input('enter1'))
#     b = int(input('enter2'))
#     c = int(input('enter3'))
#     average = (a + b + c) / 3
#     print(average)
#     return 'done' ' '  '''here value store'''
#
# avg()
# print('thankyou')
# a=avg()
# print(a)








'''default argument'''
# def goodday(name,ennding='thankyou'):
#     print('good day'+name)
#     print(ennding)
# goodday('harry')


'''if i give the ending value than take but i don't give then it will take defaule argument 
for example'''

# def goodday(name,ennding='thankyou'):
#     print('good day'+name)
#     print(ennding)
# goodday('harry','thanks')







'''recursion---
repeatatly coll it self
             '''



# def fact(n):
#     if (n==1 or n==0):
#         return 1
#     return n*fact(n-1)
# n=int(input('enter the number'))
# print('the factorial of this number is:'+fact(n))









'''practice set'''
# find greatest number using function



# def greatest(a,b,c):
#     if (a>b and a>c):
#         print(a,'is greatest number')
#     elif (b>a and b>c):
#         print(c,'is greatest number')
#     elif(c>b and c>a):
#         print(c,'c is greatest number')
# greatest(1,2,3)
# greatest(input('enter1'),input('enter2'),input('enter3'))







# def factorial(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n*factorial(n-1)
# a=factorial(int(input('enter the number:')))
# print(a)
























#wap to find uppercase char inside string
# def uppercase():
#     a=input('enter the string:')
#     for i in a:
#         if 'A'<=i<='Z':
#             print(i, end=' ',sep='--')
# uppercase()
# uppercase()


#
# def lest():
#     a=[1,10,19,14,38,95]
#     li=[]
#     for i in range(0,len(a),2):
#        if a[i]%5==0:
#            li=li+a[i]
#        print(li)
#     lest()
#


# def lt():
#     a=[1,10,39,54,68,85]
#     li=[]
#     for i in range(0,len(a)):
#         if i%2==0:
#             if type(a[i]) == int and a[i] % 5 == 0:
#              li.append(a[i])
#     print(li)
#     lt()


# def lt():
#     l=[1,10,19,14,38,95]
#     out=[]
#     for i in range(0,len(l)):
#         if type(l[i])==int:
#             if i%2!=0 and l[i]%5==0:
#                 out.append(l[i])
#     print(out)
# lt()




# def vishal():
#     a='hai hello how are you'
#     dic={}
#     b=a.split()
#     for i in range(0,len(b)):
#         dic[b[i]]=len(b[i])
#         print(dic)
# vishal()



#we can coll the function multiple time for example

# def my_fuction():
#     print('hello world')
# my_fuction()
# my_fuction()


#-------------------------------why use function---------------------------------------

'''imagine you need to convert temperatures from Fahrenheit to Celsius several times in your
program . without function, you would have to write the calculation repeatedly'''
#for example without using function
# temp=77
# celsius=(temp-32)*5/9
# print(celsius)
#
#
# temp1=80
# celsius1=(temp1-32)*5/9
# print(celsius1)
#
#
# temp2=90
# celsius2=(temp2-32)*5/9
# print(celsius2)

'''here we type same code in multiple time so reduce this multiple of time code we use function
in function we can coll the functon  multiple of time as per as user requirement'''

'''same code using function'''
# def celsius():
#     temp=float(input('enter the temp:'))
#     celsius1=(temp-32)*5/9
#     print(celsius1)
# celsius()
# celsius()
# celsius()

#-------------------------------------------------------------------------------

#WAP TO COUNT THE NUMBER OF occurence OF SPECIAL CHAR IN A STRING
# n=input('enter the string:')
# b=input('enter')
# i=0
# count=0
# while i<len(n):
#     if n[i]==b:
#         count+=1
#     i+=1
# print(count)


# def spacial_char():
#     a=input('enter the string:')
#     sp=''
#     for i in range(0,len(a),1):
#         if a[i] not in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz' and type(a[i])not in int:
#         print(a[i])
# spacial_char()




#type 2---function with argument and without written value----------------------------------------------------------------------------------------
# def add(a,b,c):
#     print(a+b+c)
# add(1,9,16)


# def add(a,b,c):
#     print(a+b+c)
# add(int(input('enter 1')),int(input('enter')),int(input('enter')))



# z='prati pravi'
# print(z.split('r',2))


# a='good morning'
# u=a.split()
# print(u)
# z=''.join(u)
# print(z)



# a='hai hello how are you'
# b=a.split()
# print(b)
# h=b[::-1]
# t=' '.join(h)
# print(h)




#type 3------------------------------------------------------------------------------------






# def add():
#     a=int(input('enter the number:'))
#     b=int(input('enter the number:'))
#
#     return a+bc
# print(add())







# def mul_div(a,b,c,d):
#     return a*b,c/d
# print(mul_div(int(input('enter a:')),int(input('enter b:')),int(input('enter c')),
#           int(input('enter d:'))))
# -------------------------------------------------------------------------------------------


# def upper_case(a):
#     out=''
#     for i in a:
#         if 'A'<=i<='Z':
#             out=out+i
#     print(out)
# upper_case(input('enter the string:'))




# def upper_case(a):
#     out=''
#
#     for i in a:
#         if 'A'<=i<='Z':
#             out=out+i
#     return out
# print(upper_case(input('enter the string')))



# def upper_case(a):
#     out=''
#
#     for i in a:
#         if 'A'<=i<='Z':
#             out=out+i
#     return out
# print(upper_case(input('enter the string')))

# ---------------------------------------------------------------------------------------------

'''function without pass argument and without return value'''
# def add():
#     a=int(input('enter the number:'))
#     b=int(input('enter the number:'))
#     print(a+b)
# add()
# add()
# add()



'''function with argument and without return value'''
# def add(a,b):
#     print(a+b)
# add(int(input('enter the number of a:')),int(input('enter the number of b:')))
# add(int(input('enter the number of a:')),int(input('enter the number of b:')))
# add(int(input('enter the number of a:')),int(input('enter the number of b:')))



'''function without argument and with return value '''
# def add():
#     a=int(input('enter the number of a:'))
#     b=int(input('enter the number of b:'))
#     return a+b
# print(add())
# print(add())
# print(add())




'''function with argument and with return value  '''
# def add(a,b):
#     return a+b
# print(add(int(input('enter the number of a:')),int(input('enter the number of b:'))))
# print(add(int(input('enter the number of a:')),int(input('enter the number of b:'))))
# print(add(int(input('enter the number of a:')),int(input('enter the number of b:'))))





# -----------------------------------------------------------------------------------------


# def add():
#     a=int(input('enter the number:'))
#     b=int(input('enter the number:'))
#     return a+b ,a*b,a/b
# print(add())




'''function with argument and with return value  '''

# def add(a,b,c):
#
#     return a+b+c
# print(add(int(input('enter the number:')),int(input('enter the number:')),int(input('enter the number:'))))


# ----------------------------------------------------------------------------

# ------------------------'''normal function colling with argument'''--------------------

'''positional argument---in this argument automatic trace the value in which given argument'''


# def add(a,b,c):
#     print(a+b+c)
#     print(a+b)
#     print(a+c)
# add(10,20,30)

'''1----add(10)  if we write this way then produce error because only one value pass in argument 
2------ add(10,30,40,50) if we write this way then produce error because we pass as a arument only 
three value'''

'''keyword argument---in this argument we assign the value of the argument'''

# def add(a,b,c):
#     print(a+b+c)
#     print(a+b)
#     print(a+c)
# add(c=10,a= 20,b= 40)


'''combination of positional and keyword argument'''


# def add(a,b):
#     print(a+b)
#
# add(10,b=90)






#-------------------positional only argument----------------------------------------

'''positional only argument is indicate with forward slash(/)'''

'''in function declaration end of the parameter if we specify (/) 
then that function will accept'''

# def mul(a,b,c,/):
#     print(a*b*c)
# mul(10,20,30)
# mul(a=10,b=30,c=40) type error if we pass in this error



#------------------------keyword only argument-----------------------------------
'''keyword only argument is indicate with (*)
in function declaration beginning of the parameter 
we can't pass positional argument and we can interchange the keyword argument when we 
are calling the function for example'''




# def sub(*,a,b,c):
#     print(a-b-c)
# sub(a=50,b=20,c=10)
# sub(c=40,a=100,b=20)
# add(10,20,30)

# sub(10,20,30) if in this method we write this way then produce beautiful error😢😢😢
#sub(a=10,b=20,30) if in this method we write this way then produce beautiful error😢😢😢




#--------------------combination of positional only and keyword only arg----------------
'''only positional argument denoted by (/) and only keyword argument denoted by(*)'''



# def add(a,b,/,*,c,d):
#     print(a+b+c+d)
# add(20,20,c=50,d=80)
# add(10,30,d=4,c=2)
# add(10,20,30 50) 😢😢😢 produce error because take only 2 positional but we give 4 positional value
# add(a=1,b=40,c=45,d=50)  😢😢😢 produce error because take only 2 keyword only but we give 4 keyword value




#-----------combination of keyword only and positional argument------------------




'''this way is not possible for example'''

# def div(*,a,b,c,d,/):
#     print(a/b/c/d)
# div(a=10,b=40,5,6)

# produce error kp in not possible 😒




#-------------------variable positional only keyword---------------------------------

'''if a user don't know how many positional argument will pass when we do 
function in that case we go variable positional only keyword
it denoted wit '*args' it will accept any number of positional argument and it will store in 
tuple format '''

# def sqr(*args):
#     print(args)
# sqr()
# sqr(2,4)
# sqr('ram', 'is','a' ,'good', 'boy')



#---------------variable keyword  only argument-------------------------------
'''if a user does not know how many keyword argument will pass in that case we go variable keyword
only argument
it will denoted by(**kwargs)
it will display the value in dict format'''

# def cube(**kwargs):
#     print(kwargs)
# cube(a=2,b=3)







#--------------variable positional only arg and variable keyword only argument-----------
'''when we don't know how many positional and keyword argument then we go for this case
 it will denoted by (*args,**kwargs)
 it will display the value in tuple and dict format'''

# def ex(*args,**kwargs):
#     print(args,kwargs)
# ex(10,30,t=3,y=8)

#------------------------------end😎😎--------------------------------------------------





# def add(*args):
#     print(args)
# add(1,2,3,)






# def add(**kwargs):
#     print(kwargs)
# add(a=1,b=3,c=4)



# ------------------------------------------------------------------------------------------------

'''practice'''
'''function add two number using return '''


# def add():
#     a=int(input('enter the number 1:'))
#     b=int(input('enter the number 2:'))
#     return a+b
# a=add()
# print(a)


# def add():
#     a=int(input('enter the number 1:'))
#     b=int(input('enter the number 2:'))
#     c=a+b
#     print(c)
# add()
# add()
# add()






# def add(a,b):
#     print(a+b)
# add(int(input('enter the number1:')),int(input('enter the number2:')))
# add(int(input('enter the number1:')),int(input('enter the number2:')))
# add(int(input('enter the number1:')),int(input('enter the number2:')))
# add(int(input('enter the number1:')),int(input('enter the number2:')))






'''sum, sub, mul, div'''
# def add(a,b):
#     print(a+b)
#     print(a-b)
#     print(a*b)
#     print(a/b)
# add(int(input('enter the number1:')),int(input('enter the number2:')))
# add(int(input('enter the number1:')),int(input('enter the number2:')))
# add(int(input('enter the number1:')),int(input('enter the number2:')))
# add(int(input('enter the number1:')),int(input('enter the number2:')))





'''check the number even or odd using function'''



# def check():
#     a=int(input('enter the number:'))
#     if a%2==0:
#         print(a,'is a even number ')
#     else:
#         print(a,'is a odd number')
# check()
# check()
# check()




''' Function to Find Maximum of Two Numbers'''
# def max():
#     a=int(input('enter the number1:'))
#     b=int(input('enter the number2'))
#     if a>b:
#         print(a, 'is a greater number')
#     else:
#         print(a, 'is not greater number')
# max()
# max()



'''Function to Find Factorial'''


# def fact():
#     a=int(input('enter number1:'))
#     fact=1
#     i=1
#     while i<=a:
#         fact=fact*i
#         i+=1
#     print(fact)
# fact()




'''Function to Count Vowels in a String'''
# def no_vwl():
#     a=input('enter the string:')
#     count=0
#     i=0
#     while i<len(a):
#         if a[i] in 'aeiou' or a[i] in 'AEIOU':
#             count+=1
#         i+=1
#     print(count)
# no_vwl()

# =================================================================================================
# Write a function to add two numbers.
# def add():
#     a=int(input('enter the first number:'))
#     b=int(input('enter the second number:'))
#     print(a+b)
# add()
# add()







# Write a function to find the square of a number.
# def Square():
#     a=int(input('enter the number:'))
#     print(a**2)
# Square()
# Square()




# Write a function to check whether a number is even or odd.
# def check():
#     a=int(input('enter the number'))
#     if a%2==0:
#         print(a,'is a even number')
#     else:
#         print(a,'is not a even number')
# check()
# check()








# Write a function to find the largest of two numbers.
# def largest():
#     a=int(input('enter the number:'))
#     b=int(input('enter the second number'))
#     if a>b:
#         print(a,'is a largest number')
#     else:
#         print(b,'is a largest number')
# largest()
# largest()
# largest()








# Write a function to calculate factorial of a number.
# def fact():
#     n = int(input('Enter the number: '))
#
#     facto = 1
#     i = 1
#
#     while i <= n:
#         facto = facto * i
#         i += 1
#
#     print("Factorial is:", facto)
#
#
# fact()







# Write a function to check prime number.

# def Prime():
#     a=int(input('enter the number:'))
#     list=[]
#     i=1
#     while a>=i:
#         if a%i==0:
#             list.append(i)
#         i+=1
#     if len(list)==2:
#         print(a,'is a prime number')
#     else:
#         print(a,'is not a prime number')
# Prime()
# Prime()









# Write a function to reverse a string.
# def res():
#     a=input('enter the string:')
#     i=len(a)-1
#     while i>=0:
#         print(a[i],end=' ')
#         i-=1
# res()
# res()







# Write a function to find Fibonacci series up to n terms
# def fibbonacci():
#     n=int(input('enter the numer:'))
#     a=0
#     b=1
#     i=0
#     while i<=n:
#         print(a,end=' ')
#         c=a+b
#         a=b
#         b=c
#         i+=1
# fibbonacci()
# fibbonacci()






# Write a function to remove duplicates from a list
# def remove_duplicate():
#     a = eval(input('enter the list:'))
#     b=[]
#     i=0
#     while i<len(a):
#         if a[i] not in b:
#             b.append(a[i])
#         i += 1
#     print(b)
# remove_duplicate()














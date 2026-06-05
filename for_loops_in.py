# # WAP TO PRINT 1 TO 100 NUMBER
# # for i in range(0, 101,+1):
# #
# #
# # for i in range(2,10,):
# #         print(i)
# #
# #
# # print(list(range(1,10)))
# #
# # print(str(range(1,10)))
# # print(tuple(range(1,10)))
# # print(set(range(1,10)))
# # print(dict(range(1,10)))
# # ----------------------------------------------------------------------------------------

# # a='hitesh'
# # for i in a:
# #         print(i)
#
#
# # b={1,2,3,4}
# # for i in b :
# #         print(i)
#
#
# # d={1:'a',2:'b',3:'c'}
# # count=0
# # for i in d:
#         # print(i)
#         # print(d[i])
#         # count+=1
#         # print(count)
#
# # a='sahil'
# # rev=''
# # for i in a :f
# #         rev=i+rev
# # print(rev)
# #
#
#
#
# for i in range(1,6,1):
#     print(i)
#



# for k in range(1,3,1)
# for i in range(0,11,2):
#     print(i)



# for i in range(101):
#          print(i,end=' #')
#
#
#


# a={1,2,3,3,4}
# print(a)





# a='rajani'
# rev=''
# for i in a:
#     rev=i+rev
# print(rev)




# a={1:'a',2:'b'}
# # print(a.keys())
# # print(a.values())
# n=([1, 2])
# m=(['a', 'b'])
# a={}
# i=0
# while i<len(n):
#    a[m[i]]=n[i]
#    i+=1
# print(a)





#FIND THE MULTIPLICATION OF FLOAT VALUE
# a={'hii':7.8,4j+9:9,True:8.5,10:9.2}
# mul=1
# for i in a:
#    if type(a[i])==float:
#       mul=mul*a[i]
# print(mul)




#SPLIT ()
# a='hii good morning'
# print(a.split('o'))
# print(a.split('o',2))
# print(a.split('o',1))




# a=input('enter the string:')
# z={}
# b=a.split()
# for i in b :
#
#     z[i]=len(i)
# print(z)




# #find factorial of the number using for loop
# a=int(input('enter the number:'))
# fact=1
# for i in range(1,a+1):
#     fact = fact * i
#
# print(fact,'factorial of the number')


#wap to print all the palindrome number in range of 100 to 1000
# a=int(input('enter the number:'))
# rav=1
# dum=a
# for digit in a:
#     d= a % 10
#     rav=rav*10+int(d)
#     a//=10
# if dum==rav:
#     print(rav,'palindrome num')
# else:
#     print(rav,'palindrome num is not')





#
# for i in range (1,11,2):
#     print(i)



'''string'''
from itertools import count

# a='khusi'
# for i in a :
#     print(i)





'''list'''
# a=[10,20,30]
# for i in a :
#     print(i)



'''tuple'''
# b=(10,20,30)
# for i in b:
#     print(i)


'''dict'''
# z={'a':10,'b':30}
# for i in z:
#     print(i)
#     print(z[i])





'''set'''
# n={1,2,4,4}
# for i in n:
#     print(i)


# a={'a':1,'b':2,'c':3,'d':4}
# count=0
# for i in a:
#     count+=1
# print(count)





# a='funny'
# res=''
# for i in a:
#     res=a[::-1]+res
# print(res)






# a=[10,20,30,20,10]
# dup=[]
# for i in a:
#     if i != i:
#         dup[i]+=a[i]
# print(dup)






# a={1:'chutki',4:'raju','hir':'hello','king':'indrarma',19:'chin tapak dam dam',2:90.2}
# out={}
# for i in a:
#     if type(i)==int and type(a[i]):
#         out[i]=a[i]
# print(out)




 # Write a program to display the number names of the digits of a number entered by
# user, for example if the number is 231 then output should be Two Three One

# n=int(input('enter the number:'))
# out=''
# num=str(n)
# for i in num:
#     if i=='1':
#         out+=' one'
#     elif i=='2':
#         out+=' two'
#     elif i=='3':
#         out+=' three'
#     elif i=='4':
#         out+=' four'
#     elif i=='5':
#         out+=' five'
#     elif i=='6':
#         out+=' six'
#     elif i=='7':
#         out+=' seven'
#     elif i=='8':
#         out+=' eight'
#     elif i=='9':
#         out+=' nine'
# print(out, end='  ',sep=' ')










# Write a program to print the factorial of a number accepted from user.
# n=int(input('enter the number:'))
# fact=1
# for i in range(n,1,-1):
#     fact=i*fact
# print(fact)










# Write a program to enter the numbers till the user wants and at the end it should
# display the sum of all the numbers entered


# n=int(input('enter the number:'))
# sum=0
# for i in range (n):
#     digit=n%10
#     sum=sum+digit
#     n//=10
# print(sum)




# n=int(input('enter the number:'))
# res=0
# for i in range(n):
#     if n>0:
#         digit=n%10
#         res=res*10+digit
#         n//=10
# if n==res:
#     print(n,'is a palindrome number')
# else:
#     print(n,'is not palindrome number')





#find the average of first 10 natural number

# sum=0
# for i in range(1,11):
#     sum+=i
# print(sum/10)



 # Write a program to accept 10 numbers from the user and display the largest & smallest
# number number.

#
# list=[]
# for i in range(10):
#     n=int(input('enter the number:'))
#     list.append(n)
# list.sort()
# print(list)
# print('largest number--',list[-1])
# print('smallest number--',list[0])




# Q31. Write a program to display sum of odd numbers and even numbers separately that fall
# between two numbers accepted from the user.(including both numbers) using while loop.
# num1=int(input('enter the number1:'))
# num2=int(input('enter the number2:'))
# sum_even=0
# sum_odd=0
# for i in range(num1,num2+1):
#     if i%2==0:
#         sum_even+=i
#     else:
#         sum_odd+=i
#
# print('sum of even number--',sum_even)
# print('sum of odd number--',sum_odd)







# Q32. Write a program to display all the numbers which are divisible by 13 but not by 3
# between 100 and 500.(exclusive both numbers)

# list=[]
# for i in range(100,501):
#     if i%13==0 and i%3!=0:
#         list.append(i)
# print(list)











# Q33. Write a program to print the following series till n terms.
# 2 , 22 , 222 , 2222 _ _ _ _ _ n terms

# n=int(input('enter the number:'))
# num=0
# for i in range(1,n+1):
#     num=num*10+2
#     print(num)



# Q34. Write a program to print the following series till n terms.
# 1 4 9 16 25 _ _ _ _ _ n terms.


# n=int(input('enter the number:'))
# out=1
# for i in range(1,10,2):
#     print(out)
#     out+=2+i
# print(out)



# a={'string':50.5,'mango juice':78.9,'faiz':42,1:2.9,'water':70,'miranda':78.2,'ice':40.2}
# mul=1
# for i in a:
#     if (type(a[i])==float and type(i)==str:
#         if len(i)>3
#         mul=mul * a[i]
# print(mul)




#sum even integer value at even index position

# a=[10,4.5,40,50,9.6,100,200,400]
# sum=0
# for i in range(0,len(a),2):
#     if type(a[i])==int:
#         sum+=a[i]
# print(sum)

'''prime number'''
# n=int(input('enter the number'))
# out=[]
# for i in range(1,n+1):
#     if n%i==0:
#         out.append(i)
#
#
# if len(out)==2:
#     print('it is a prime number')
# else:
#     print('it is not prime number')



'''fibonacci series'''
# n=int(input('enter the number:'))
# a=0
# b=1
# for i in range(n):
#     print(a)
#     b+=a
#     a=b-a



# a=['naveen','3veni','atul',45,99,103]
# res=0
# for i in a:
#     if type(a[i])==int:
#         digit=a[i]%10
#         res=res*10+digit
#         a[i]//=10
# print(res)





# a=[100,300,65,40,200]
# out=[]
# sum=0
# for i in a:
#     if i!=a:
#         sum+=i
#         out.append(sum)
# print(out)










'''nested for loop'''
# for i in range(2,8,2):
#     for j in range(4,7):
#         for k in range(10,18):
#             print(i, j,k)
#


# a='i hate yuouuu'
# u=a.split()
# out={}
# for i in u:
#     count=0
#     for k in i:
#         count+=1
#         out[i]=count
# print(out)



a='kabab is pyarrr'
b=a.split()
for i in b:












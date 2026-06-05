#WAP TO CHECK WHETHER THE GIVEN IS EVEN OR NOT IF IT IS EVEN PRINT SQUARE OF THE
# NUMBER IF IT IS ODD PRINT CUBE OF THE NUMBER
# n=int(input('enter the number:'))
# i=0
#
# if n%2==0:
#      print(n**2)
#      i+=1
# else:
#  print(n**3)


#-----------------------------------------------------------------------------------------------


#WAP TO CHECK WHETHER THE GIVEN STRING IS CHAR OR NOT

# s=input('enter the string')
# i=0
# if type(s)==str:
#  i+=1
#
# print('given char is string')
#

#-----------------------------------------------------------------------------------------------

#wap TO CHECK WHETHER THE GIVEN CHARACTER IS UPPERCASE OR NOT
# s=input('enter the string:')
# i=0
#
# if 'A'<=s[i]<='Z':
#     i+=1
# print('given string is in uppercase')



#--------------------------------------------------------------------------------
#4-WAP TO CHECK WHETHER THE GIVEN CHAR IS ALPHABET OR NOT
# s=input('enter the char:')
# i=0
# if 'a'<=s[i]<='z' or 'A'<=s[i]<='Z':
#      i+=1
# print('given char is alphabet')




#--------------------------------------------------------------------------------
#5-WAP TO CHECK WHETHER THE GIVEN DATA IS MUTABLE DT OR NOT
# n=eval(input('enter the data:'))
# if type(n) in [list,set,dict]:
#     print(n,'is a mutable datatype')
# else:
#     print(n,'is not mutable datatype')


#--------------------------------------------------------------------------------
#6-wap to check wether the given data is individual dt of collection datatype
# n=eval(input('enter the data:'))
# if type(n) in [int,bool,complex,float]:
#     print(n,'is individual datatype')
# else:
#     print(n,'is collection datatype')


#--------------------------------------------------------------------------------
#7-wap to check the last value inside a list is complex
# n=eval(input('enter the list:'))
# if type(n)==list:
#     if type(n[::-1])==complex:
#         print(n[-1],'is complex ')
#     else:
#         print(n[-1],'is not complex')
# else:
#     print(n,'is not list')
#--------------------------------------------------------------------------------
#8-wap to check wether the given string is palindrome or not
# n=input('enter the string:')
# if n[::-1]==n:
#     print(n,'is palindrome string')
# else:
#     print(n,'is not palindrome string')










#--------------------------------------------------------------------------------
#9-wap to check whether the number is positive or negative
# n=int(input('enter the number:'))
# if n>0:
#     print(n,'is positive number')
# else:
#     print(n,'is negative number')

#--------------------------------------------------------------------------------
#10=consider a tuple of length 2 and check whether the tuple is homogeneous
# n=eval(input('enter the tuple:'))
# if n[0]==int and n[1]==int:
#     print(n,'is homogeneous')
# else:
#     print(n,'is not homogeneous')

#--------------------------------------------------------------------------------

#11-consider a char input if it is uppercase convert in to lower case vice  versa if it digit
#print the reminder when it is divided by 3 else if it special char print its ascii value



#--------------------------------------------------------------------------------


#12-wap to find the smallest of 3 number
# a=int(input('enter the number:'))
# b=int(input('enter the number:'))
# c=int(input('enter the number:'))
# if a>b:
#     if a>c:
#         print(a,'is a greatest number')
#     else:
#         print(c,'is a greatest number')
# elif b>c:
#     print(b,'is greatest number')
# else:
#     print(c,'is greatest number')

#------------------------------------------------------------------------
#13-wap to print 'fizz' if the given num is multiple of 3 print 'buzz' if the given num is multiple
#of 5 and print fizz buzz if the num is multiple of both num
# n=int(input('enter the number:'))
# if n%3==0:
#     print(n,'is multiple of 3')
#     if n%5==0:
#         print(n,'is multiple of 5')
#         if n%3==0 and n%5==0:
#             print(n,'is multiple of both num 3 AND 5')
#         else:
#             print(n,'is not multiple of both num')
#     else:
#         print(n,'is not multiple of 5')
# else:
#     print(n,'is not multiple of 3')




#-----------------------------------------------------------------------------
#14-wap to print middile char of the given string only it is uppercase char
# n=eval(input('enter the string;'))
# print(n[len(n)//2])

#----------------------------------------------------------------------------
#15-WAP TO FIND THE SMALLEST OF 4 NUMBER
# a=int(input('enter the val1:'))
# b=int(input('enter the val2:'))
# c=int(input('enter the val3:'))
# d=int(input('enter the val4:'))
# if a<b:
#     if a<c:
#         if a<d:
#             print(a,'a is smallest number')
#         else:
#             print(d,'d is smallest number')
#     elif c<d:
#         print(c,'c is smallest number')
#     else:
#         print(d,'d is smallest number')
# elif b<c:
#     if b<d:
#         print(b,'b is smallest number')
#     else:
#         print(d,'d is smallest number')
# elif c<d:
#     print(c,'c is smallest number')
# else:
#     print(d,'d is smallest number')

#------------------------------------------------------------------------------------
#16-wap to login the instagram  with valid username and password


#------------------------------------------------------------------------------------
#17-wap to print the reversed string only if it starting vowel ending with consonant and having a
#middle val
# n=input('enter the string:')
# if n[0] in 'aeiouAEIOU':
#     if n[-1] in 'bcdfghjklmnpqrstvwxyz':
#         print(n[::-1])
#     else:
#         print('string not end with consonant')
# else:
#     print('string is not start with vowel ')

#-----------------------------------------------------------------------
#19-wap to print reversed num
# n=int(input('enter the number:'))
# i=0
# rev=0
# while i<n:
#     digit=n%10
#     rev=rev*10+digit
#     n=n//10
# print(rev)

#---------------------------------------------------------------
# 18-wap to factorial of the number
# n=int(input('enter the number:'))
# i=1
# mul=1
# while i<=n:
#     mul=mul*i
#     i=i+1
# print(mul)

#-----------------------------------------------------
#20-Toggle
# s=input('enter the string:')
# i=0
# while i<len(s):
#     if 'A'<=s[i]<='Z':
#         print(chr(ord(s[i])+32),end='')
#     else:
#         print(chr(ord(s[i])-32),end='')
#         i+=1
#-----------------------------------------------------

#product of digits
# n=int(input('enter the number:'))
# i=0
# mul=1
# while i<=n:
#     digit=n%10
#     mul=mul*digit
#     n//=10
#     i+=1
# print(mul,'multiplication of digits')

#-------------------------------------------------------------------------
#remove duplicate from list
# l=eval(input('enter the list:'))
# i=0
# l1=[]
# while i<len(l):
#     if l[i] not in l1:
#         l1.append(l[i])
#     i+=1
# print(l1)





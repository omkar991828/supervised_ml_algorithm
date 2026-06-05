#WAP T PRINT QSPIDER FOR 5 TIME
# a=0
# while a<5:
#     print("qspiders")
#     a=a+1
from math import factorial

#print 1 to 10 number
# i=1
# while i<11:
#     print(i)
#     i=i+1










#PRINT EVEN NUMBR FROM 1 TO 10
# i=0
# while i<11:
#     print(i,end='')
#     i=i+2













#WAP TO PRINT ODD NUMBER FROM 1 TO 10
# i=1
# while i<11:
#     print(i)
#     i=i+2



#print table of the 2
# n=int(input('enter the value:'))
# i=1
# while i<=10:
#     print(n,'*',i,'=',n*i)
#     i=i+1










#WAP TO PRINT SUM OF N NATURAL NUMBER
# n=int(input('enter the number:'))
# i=1
# sum=0
# while i<=n:
#     sum = sum + i
#     i = i + 1
# print(sum)













#MULTIPLICATION  of N NATURAL NUMBER(factorial)
# n=int(input('enter the number:'))
# i=1
# mul=1
# while i<=n:
#     mul=mul*i
#     i=i+1
# print(mul)





#WAP TO PRINT LOWER CASE OF GIVEN STRING
# u=input('enter the string:')
# i=0
# st=''
# while i<len(u):
#     if 'a'<=u[i]<='z':
#         st=st+u[i]
#     i+=1
#
# print(st)
#












#WAP TO FETCH EVEN INDEX CHARACTER FROM A STRING
# str=input('enter the string:-')
# i=0
# while i<len(str):
#     print(str[i],end=' ')
#     i+=2










#WAP TO PRINT THE SUM OF INTEGER FROM A LIST
# n=eval(input('enter the list:-'))
# i=0
# sum=0
# while i<len(n):
#     if type(n[i])==int:
#         sum=sum+n[i]
#     i+=1
# print(sum)















#WAP TO FACTORIAL OF GIVEN NUMBER
# n=int(input('enter the number:-'))
# i=1
# fact=1
# while i<=n:
#     fact=fact*i
#     i+=1
# print(fact)












#WAP TO CHECK WHETHER THE GIVEN IS PALINDROME OR NOT
# s=input('enter the string:')
# i=0
# res=""
# while i<len(s):
#     res=s[i]+res
#     i=i+1
# if s==res:
#     print(res,'given string is palindrome')
# else:
#     print('string is not palindrome')



#WAP TO MULTIPLY ALL THE FLOAT VAL INSIDE A LIST ONLY AT EVEN INDEX POSITION

# n=eval(input('enter the list:'))
# i=1
# mul=1
# while i<len(n):
#     if type(n[i])==float and i%2==0:
#         mul=mul+n[i]
#     i=i+1
# print(mul)




# #wap to fetch uppercase char lower case char number, special char
# n=input('enter the string:')
# i=0
# upchar=''
# lochar=''
# num=''
# schar=''
# while i<len(n):
#     if 'A'<=n[i]<='Z':
#         upchar = upchar + n[i]
#
#     elif 'a'<=n[i]<='z':
#         lochar=lochar+n[i]
#
#     elif '0'<=n[i]<='9':
#         num=num+n[i]
#
#     else:
#         schar=schar+n[i]
#
#     i=i+1
#
# print(upchar,'-upperchar')
# print(lochar,'-lowerchar')
# print(num,'-number')
# print(schar,'-special char')



#wap to print reverse number without using inbuilt char
# n=int(input('enter the number:'))
# rev=0
# i=0
# while i<n:
#     digit=n % 10
#     rev=rev*10+digit
#     n=n//10
# i=i+1
# print(rev)




#*********************************STARTINGGGGGGG************************************************************

#gpt

#wap num 1 to 10

# i=1
# while i<=10:
#     print(i)
#     i+=1



#WAP EVEN NUMBER
# n=int(input('enter the number'))
# i=0
# while i<n:
#     print(i)
#     i+=2



#WAP FIND SUM OF FIRST 10 NATURAL NUMBER
# n=10
# i=1
#
# sum=0
# while i<=n:
#     sum=sum+i
#     i+=1
# print(sum)



#FACTORIAL OF NUMBER
# n=int(input('enter the number:'))
# i=1
# fact=1
# while i<=n:
#     fact=fact*i
#     i+=1
# print(fact,'factorial of numbers')





#reverse number
# n=int(input('enter the number:'))
# rev=0
# i=0
# while i<n:
#     digit=n%10
#     rev=rev*10+digit
#     n=n//10
# print(rev)





#count num
# n=int(input('enter the number;'))
# i=0
# count=0
# while i<n:
#     digit=n%10
#     count=count+1
#     n=n//10
#
# print(count)





#FIND THE SUM OF DIGIT
# n=int(input('enter the number:'))
# i=0
# sum=0
# while i<n:
#     digit=n%10
#     sum=sum+digit
#     n=n//10
# print(sum)





#check the number is palindrome
# n=int(input('enter the number:'))
# i=0
# rev=0
# while i<n:
#     digit=n%10
#     rev=rev*10+digit
#     n=n//10
# print(rev)
# if rev==n:
#     print('number is palindrome ')
# else:
#     print('number is not palindrome')



# #WAP 5 STAR
# i=1
# while i<=5:
#     print('*',end='')
#     i+=1




#PRINT TRIANGLE OF STAR
# i=1
# while i<=5:
#     print('*'* i)
#     i+=1






#PRINT INVERTED PYRAMID
# i=5
# while i>=1:
#     print('*'*i)
#     i-=1

#print stat pyramid



#WAP FIRST 10 SQUARES
# n=10
# i=0
# while i<=n:
#     print(i,'--',i**2)
#     i+=1






#LARGEST DIGIT IN A NUMBER
# n=int(input('enter the number:'))
# i=0
# largest=0
# while i<10:
#     digit=n%10
#     if digit >largest:
#       largest=digit
#     n=n//10
#     i+=1
# print(largest,'largest digit of the number')


#print both lowest and highest
#n=int(input('enter the number'))
# low=9
# high=0
# while n>0:
#     digit=n%10
#     if digit>high:
#         high=digit
#     elif digit<low:
#         low=digit
#     n//=10
# print(high,'highest number')
# print(low,'lowest of the number')










#PRINT SMALLEST DIVISIBLE OF A NUMBER
# n=int(input('enter the number:'))
# small_div=1
# i=2
# smallest_div=2
# while i<n:
#     if n%i==0:
#         print(i,'is smallest divisible of',n)
#         break
#     i+=1
# else:
#     print(n,' is a prime number')








#WAP TO PRINT NUMBER IN A TRIANGLE
# i=1
# while i<=5:
#     j=1
#     while j<=i:
#         print(j,end='')
#         j+=1
#     print()
#     i+=1




#WAP TO PRINT EVEN NUMBER PATTERN
# n=int(input('enter the number:'))
# i=0
# while i<=n:
#     print('*'*i)
#     i+=2







#WAP TO PRINT COUNTDOWN TIME
# i=10
# while i>0:
#     print(i)
#     i-=1
# print("time's up")





#WAP TO PRINT SUM OF EVEN NUMBER BETWEEN 1 TO 50
# i=0
# n=50
# sum=0
# while i<=50:
#     sum = sum + i
#     if n%2==0:
#         print(sum)
#
#
#     i+=1








#CHECK THE ARMSTRONG NUMBER
# n=int(input('enter the number:'))
# temp=n
# sum=0
# while n>0:
#     digit=n%10
#     sum=sum+digit ** 3
#     n=n//10
# if sum==temp:
#     print(temp, 'is a armstrong number')
# else:
#     print(temp,'is not armstrong number')



#WAP A 10 EVEN NUMBERS
# i= 0
# count = 1
# while  i in range(100):
#     if count <= 10 :
#         if i%2==0:
#             print(i)
#             count+=1
#     i+=1








#WAP TO PRINT 10 FIRST ODD NUMBER
# n=100
# i=0
# count=1
# while i<n:
#     if count<=10:
#         if i%2!= 0:
#             print(i)
#             count+=1
#     i+=1








# Write while loop statement to print the following series: 10, 20, 30 … … 300
# n=300
# i=1
# while i<=300:
#     if i<=30:
#         print( i * 10, end=' ')
#     i += 1



# Q7. Write a while loop statement to print the following series 105, 98, 91 ………7.
# i=105
# n=7
# while i>=n:
#     print(i,)
#     i-=1








# Q8. Write a program to print the first 10 natural number in reverse order using while loop
# i=10
# n=1
# while i>=n:
#     print(i)
#     i-=1










# Q10. Write a program to print sum of first 10 Even numbers.
# i=0
# n=100
# sum=0
# count=0
# while i<n:
#     if count<=10:
#         if i%2==0:
#             sum=sum+i
#
#             count+=1
#     i+=1
# print(sum)







# Q11. Write a program to print table of a number entered from the user.
# n=int(input('enter the number:'))
# i=1
# while i<=10:
#     print(n,'*',i,'=',n*i)
#     i+=1






# --------------------------------------------------------------------------------------------
# Q12. Write a program to print all even numbers that falls between two numbers (exclusive
# both numbers) entered from the user using while loop.(not run)
# num = int(input ("Enter the 1st digit : "))
# num1 = int(input ("Enter the 2nd digit : "))
# i = num
# while i in range(num,num1+1):
#     if i%2==0:
#         print(i)
#     i+=1
# --------------------------------------------------------------------------------------------



# Q13. Write a program to check whether a number is prime or not using while loop.
# A prime number can’t be divided evenly by any number except 1 and itself.(number 1 is not prime.)

# n=int(input('enter the number:'))
# i=2
# if n<i:
#     print(n,'is not a prime number')
# else:
#      while n%i!=0:
#       i+=1
#      if n==i:
#        print(n,'is a prime number')
#      else:
#         print(n,'is not prime number')











#14 Write a program to find the sum of the digits of a number accepted from the user

# n=int(input('enter the number:'))
# i=0
# sum=0
# while i<=n:
#     digit=n%10
#     sum=sum+digit
#     n=n//10
#
#     i+=1
# print(sum,'sum of the digit')



# Q15. Write a program to find the product of the digits of a number accepted from the user
# n=int(input('enter the number:'))
# i=0
# mul=1
# while i<=n:
#     digit=n%10
#     mul=mul*digit
#     n//=10
#     i+=1
# print(mul,'multiplication of digits')




# Q16. Write a program to reverse the number accepted from user using while loop.
# n=int(input('enter the number:'))
# rev=0
# while n!=0:
#     digit=n%10
#     rev=rev*10+digit
#     n//=10
# print(rev)





# Q21. Write a program to add first n terms of the following series using a while loop:
# 1/1! + 1/2! + 1/3! + …….. + 1/n!
# num = int(input("Enter the Number: "))
# i=1
# count = 0
# fact = 1
# while i <=num:
#     # print(i)
#     fact*=i
#     count+=1/fact
#     i+=1
# print(count)






# Q22. Write a program to enter the numbers till the user wants and at the end it should
# display the sum of all the numbers entered.
# i=1
# sum=0
# while i>0:
#     n=int(input('enter the number:'))
#     sum+=i
#     i+=1
#     print(sum)








# Q23. Write a program to enter the numbers till the user enter ZERO and at the end it should
# display the count of positive and negative numbers entered.
# a=int(input('enter the number'))
# if a<0:
#      print('number is negative')
# else:
#     print('number is possitive')






























#**********************************ENDINGGGGGGGGG********************************************************


# WAP TO TOGGLE STRING(convert upper case into lower case)
# s=input('enter the string:')
# i=0
# while i<len(s):
#     if 'A'<=s[i]<='Z':
#         print(chr(ord(s[i])+32),end='')
#     else:
#         print(chr(ord(s[i])-32),end='')
#         i+=1







# wap to get the following result
# s=input('enter the string 1:')
# t=input('enter the string 2:')
# i=0
# count=0
# while i<len(s):
#     if s==s[i]:
#         count=count+1
#         print(s)
#         i+=1
# while i<len(s):
#     if t==t[i]:
#         count=count+1
#         print(t)
#         i+=1
# print(count)







#WAP TO PRINT LEN OF THE LEST
# n=eval(input('enter the list:'))
# count=0
# i=0
# while i<len(n):
#     count+=1
#     i+=1
# print(count)





#WAP TO PRINT SUM OF EVEN VALUE IN ODD INDEX POSITION
# s=eval(input('enter the list:'))
# i=1
# su=0
# while i<len(s):
#     if type(s[i])==int:
#         su=su+s[i]
#     i+=2
# print(su)






#WAP TO REMOVE DUPLICATE FORM LIST
# l=eval(input('enter the list:'))
# i=0
# l1=[]
# while i<len(l):
#     if l[i] not in l1:
#         l1.append(l[i])
#     i+=1
# print(l1)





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


#WAP











#wap to print star pyramid
# n=5
# i=0
# while i <= n :
#     print((' '*(n-i))+('*'* (2*i-1)))
#
#
#     i=i+1


















# n=int(input('enter the number:'))
# i=0
# res=0
# while i<n:
#     digit=n%10
#     res=res*10+digit
#     n=n//10
# print(res)



#WAP TO PRINT FIBONACCI SERIES
# n=int(input('enter the number:'))
# a,b=0,1
# i=0
# c=0
# while i<n:
#     print(a, end='')
#     c=a+b
#     a=b
#     b=c
#     i+=1
#
# n1=[]
# n2=[]
# d={}
# i=0
# while i<len(n1):
#     d[n1[n]]=n2[i]
#     print(d)







# n=input('enter the string:')
# i=0
# upchar=''
# lochar=''
# num=''
# schar=''
# while i<len(n):
#     if n[i]%2==0:
#     elif 'A' <= n[i] <= 'Z':
#         upchar = upchar + n[i]
#
#     elif 'a'<=n[i]<='z':
#         lochar=lochar+n[i]
#
#     elif '0'<=n[i]<='9':
#         num=num+n[i]
#
#     else:
#         schar=schar+n[i]
#
#     i=i+1
#
# print(upchar,'-upperchar')
# print(lochar,'-lowerchar')
# print(num,'-number')
# print(schar,'-special char')






# n=int(input('enter the number--'))
# res=0
# i=0
# while i<n:
#     digit=n%10
#     res=res*10+digit
#     n//=10
# print(res)







'''full pyramid'''
from itertools import count

# n=5
# i=0
# while i<=5:
#     print((' ' * (n - i)) + ('*' * (2 * i - 1)))
#     i+=1





# ---------------------------------------------------------------------------------------------------


# l=['python','is','easy']
# i=0
# st=''
# while i<len(l):
#     st=st+str(len(l[i]))
#     i+=1
# print(st)





# b='Praveen KumAr'
# i=0
# st=''
# while i<len(b):
#     if 'A'<=b[i]<='Z':
#         st = st + chr(ord(b[i]) + 32)
#     else:
#         st+=b[i]
#     i+=1
# print(st)







# a='pallavi'
# i=0
# out=''
# while i<len(a):
#     out=a[i]+out
#     i+=1
# print(out)
#








# a='number'
# i=0
# count=0
# while i<len(a):
#     i+=1
#     count+=1
# print(count)





# num=int(input('enter the number:'))
# i=0
# out=0
# while i<len(num):
#     ld=num%10
#     out=out+(ld**len(str(num)))
#     num//=10
# print(out)



'''diesirum number'''








'''check palindrome string'''

# a=input('enter the string:')
# res=''
# i=0
# while i<len(a):
#     res+=a[i]
#     i+=1
# if a==res:
#     print(a,'string is palindrome')
# else:
#     print(a,'is not palindrome')




'''check palindrome number'''
# n=int(input('enter the number:'))
# res=0
# i=0
# while i<n:
#     dig=n%10
#     res=res*10+dig
#     n//=10
# i+=1
# if n==res:
#     print(n,'is palindrome number')
# else:
#     print(n,'is not palindrome number')




'''store in dict '''
# n=['a','b']
# b=[10,20]
# m={}
# i=0
# while i<len(n):
#     m[n[i]]=b[i]
#     i+=1
# print(m)

'''prime number'''
# n=int(input('enter the number:'))
# i=1
# out=[]
# while i<=n:
#     if n%i==0:
#         out.append(i)
#     i+=1
# if len(out)==2:
#     print('it is a prime number')
# else:
#     print('it is not prime number')



'''fibonacci '''

# n=int(input('enter the number:'))
# a=0
# b=1
# i=0
# while i<=n:
#     print(a)
#     b+=a
#     a=b-a
#     i+=1
#




# n=153
# n2=n
# st=len(str(n))
# out=0
# while n>0:
#     dig=n%10
#     out=out+(dig**st)
#     n//=10
# print(out)
# if out==n2:
#     print('armstrong number')
# else:
#     print('it is not armstrong number')

# -------------------------------------------------------------------------------------------------


# Print numbers from 1 to 10 using while loop
# a=0
# while a<=10:
#     print(a)
#     a+=1


# Print numbers from 10 to 1.
# a=10
# while a>=1:
#     print(a)
#     a-=1




# Print all even numbers from 1 to 50.
# a=0
# while a<=50:
#     print(a)
#     a+=2




# Print all odd numbers from 1 to 50
# a=1
# while a<=50:
#     print(a)
#     a+=2


# Find sum of first 10 natural numbers.
# a=0
# sum=0
# while a<=10:
#     sum+=sum+a
#     a+=1
# print(sum)






# Find sum of even numbers from 1 to 100

# a=0
# sum=0
# while a<=100:
#     sum+=a
#     a+=1
# print(sum)




# Print multiplication table of a number.
# num=int(input('enter the number:'))
# a=0
# while a<=10:
#     print(num,'*',a,'=',num*a)
#     a+=1





# Count number of digits in a number.
# n=int(input('enter the number'))
# a=1
# while a<=n:
#     a+=1
#     n//=10
# print(a)



# Reverse a number using while loop.
# n=int(input('enter the number:'))
# res=0
# a=0
# while a<=n:
#     digit=n%10
#     res=res*10+digit
#     n=n//10
#     a+=1
# print(res)




# Check whether a number is palindrome or not.
# n=int(input('enter the number'))
# m=n
# res=0
# a=0
# while n>0:
#     digit=n%10
#     res=res*10+digit
#     n//=10
#     a+=1
# if res==m:
#     print(m,'is a palindrome number')
# else:
#     print(m,'is not palindrome number')






# Find factorial of a number.

# n=int(input('enter the number'))
#
# fact=1
# while n>0:
#     fact=fact*n
#     n-=1
# print(fact)
#





# Find sum of digits of a number.
# n=int(input('enter the number'))
# sum=0
# while n>0:
#     digit=n%10
#     sum=sum+digit
#     n=n//10
# print(sum)






# Check Armstrong number.
# n=int(input('enter the nuber'))
# power=len(str(n))
# temp=n
# sum=0
# while n>0:
#     digit=n%10
#     sum=sum+digit**power
#     n//=10
# if sum==temp:
#     print(temp,'is a armstrong number')
# else:
#     print(temp,'is not a armstrong number')






# Find largest digit in a number.
# n=int(input('enter the number:'))
# largest=0
#
# while n>0:
#     digit=n%10
#     if digit>largest:
#         largest=digit
#     n=n//10
# print(largest,'is a largest digit of the number')




# Find smallest digit in a number
# n=int(input('enter the number:'))
# smallest=9
# while n>0:
#     digit=n%10
#     if smallest>digit:
#         smallest=digit
#     n=n//10
# print(smallest,'is a smallest digit of the number')









# Count even and odd digits in a numb
# n=int(input('enter the number:'))
# count=[]
# while n>0:
#     digit=n%10
#     count.append(digit)
#     n=n//10
# if len(count)%2==0:
#     print('even digit in a number')
# else:
#     print('odd digit in a number')







# Print Fibonacci series using while loop.
# n=int(input('enter the number:'))
# a=0
# b=1
# count=0
# while count<n:
#     print(a,end=' ')
#     c=a+b
#     a=b
#     b=c
#     count+=1






# Check whether a number is prime
# n=int(input('enter the number:'))
# a=1
# list=[]
# while n>=a:
#     if n%a==0:
#         list.append(a)
#     a+=1
# if len(list)==2:
#     print(n,'is a prime number')
# else:
#     print(n,'is not a prime number')






# Find HCF/GCD of two numbers
# a=int(input('enter the number:'))
# b=int(input('enter the number:'))
# i=1
# hcf=0
# while a>i and b>i:
#     if a%i==0 and b%i==0:
#         hcf=i
#     i+=1
# print(hcf)








# Reverse a string using while loop
# n=input('enter the string:')
# i=len(n)-1
# while i>=0:
#     print(n[i],end='')
#     i-=1






# Count vowels in a string.
# a=input('enter the string:')
# i=0
# count=0
# while len(a)>i:
#     if a[i] in 'aeiouAEIOU':
#         count+=1
#     i+=1
# print(count)






# Count spaces in a string.
# n=input('enter the string:')
# count=0
# i=0
# while len(n)>i:
#     if n[i] in ' ':
#         count+=1
#     i+=1
# print(count)





# Count uppercase and lowercase characters.
# n=input('enter the string:')
# upp=0
# lower=0
# i=0
# while len(n)>i:
#     if n[i] in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
#         upp+=1
#     else:
#         lower+=1
#     i+=1
# print(upp,'number of uppercase')
# print(lower,'number of lower case')









# Check palindrome string using while loop.
# n=int(input('enter the number:'))
# temp=n
# res=0
# while n>0:
#     digit=n%10
#     res=res*10+digit
#     n//=10
# if res==temp:
#     print(temp,'is a palindrome number')
# else:
#     print(temp,'is not a palindrome number')









#find the frequency of character
#
# a = input("Enter a string: ")
# ch = input("Enter a character: ")
#
# i = 0
# count = 0
#
# while i < len(a):
#     if a[i] == ch:
#         count += 1
#     i += 1
#
# print("Frequency of character is:", count)



# find the sum of  digit
# n=int(input('enter the number:'))
# i=0
# sum=0
# while i<n:
#     digit=n%10
#     sum+=digit
#     n//=10
# print(sum)


# swap two number
# a=int(input('enter the number'))
# b=int(input('enter the number'))
# a,b=b,a
# print(a,b)
# print(b,a)




# count the vowel in string
# a=input('enter the string:')
# i=0
# count=0
# while i<len(a):
#     if a[i] in 'aeiouAEIOU':
#         count+=1
#     i+=1
# print(count)


# find the largest number in a list
# a=eval(input('enter the list:'))
# i=0
# largest=a[0]
# while i<len(a):
#     if a[i]>largest:
#         largest=a[i]
#     i+=1
# print(largest)





# check prime number
# n=int(input('enter the prime number:'))
# i=1
# b=[]
# while i<=n:
#     if n%i==0:
#         b.append(i)
#     i+=1
# if len(b)==2:
#     print(n,'is a prime number')
# else:
#     print(n,'is not a prime number')





#fibbonacci series
# n=int(input('enter the number:'))
# i=0
# a=0
# b=1
# while i<=n:
#     print(a,end=' ')
#     c=a+b
#     a=b
#     b=c
#     i+=1





# find the factorial of the number
# n=int(input('enter the number;'))
# fact=1
# i=1
# while i<=n:
#     fact=fact*i
#     i+=1
# print(fact)


# check the palindrome of the string
# n=input('enter the string:')
# st=''
# i=0
# while i<len(n):
#     st=n[i]+st
#     i+=1
# if st==n:
#     print(n,'is a palindrome string')
# else:
#     print(n,'is not a palindrome string')





# palindrome number
# n=int(input('enter the number:'))
# temp=n
# res=0
# while n>0:
#     digit=n%10
#     res=res*10+digit
#     n//=10
# if res==temp:
#     print(temp,'is a palindrome number')
# else:
#     print(temp,'is not a palindrome number')




















# Remove spaces from a string.
# n=input('enter the number:')
# result=''
# i=0
# while len(n)>i:
#     if n[i]!=' ':
#         result+=n[i]
#     i+=1
# print(result)









# Print each character separately using while loop.
# a = input("Enter a string: ")
#
# i = 0
#
# while i < len(a):
#     print(a[i])
#     i += 1



# n=int(input('enter the number'))
# fact=1
# i=1
# while i<=n:
#     fact*=i
#     i+=1
# print(fact)





# n=int(input('enter the number:'))
# i=0
# res=0
# while i<n:
#     digit=n%10
#     res=res*10+digit
#     n//=10
# print(res)





# n=int(input('enter the number:'))
# fact=1
# i=1
# while i<=n:
#     fact=fact*i
#     i+=1
# print(fact)






# s=input('enter the string:')
# i=0
# res=''
# while i<len(s):
#     res=s[i]+res
#     i+=1
# print(res)




#
# n=int(input('enter the number:'))
# s=[]
# i=1
# while i<=n:
#     if n%i==0:
#         s.append(i)
#     i+=1
# if len(s)==2:
#     print(n,'is a prime number')
# else:
#     print(n,'is not a prime number')





n = int(input('Enter the number: '))

if n <= 1:
    print('Not Prime')

else:
    i = 2

    while i < n:
        if n % i == 0:
            print('Not Prime')
            break
        i += 1

    else:
        print('Prime Number')
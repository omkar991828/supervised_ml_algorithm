# Q1.Write a program to print the following using while loop 
# First 10 Even numbers 

# i= 0 
# count = 1
# while  i in range(100):
#     if count <= 10 :
#         if i%2==0:
#             print(i)
#             count+=1
#     i+=1


#  -----------------------------------------------------------------------
# Q2.First 10 Odd numbers

# i = 0                                 --- this is short method
# count = 1
# while count <=10:
#     if i%2!=0:
#         print(i)
#         count+=1
#     i+=1










# --------------------------------------------------------------------------------------------
# Q3. First 10 Natural numbers -
# Natural numbers are the counting numbers starting from 1, 2, 3, …
# i = 1
# while i in range(11):
#     print(i)
#     i+=1


        
# --------------------------------------------------------------------------------------------
# Q4. First 10 Whole numbers 
# Whole numbers are natural numbers including 0 → 0, 1, 2, 3, ….
# i = 0
# while i in range(10):
#     print(i)
#     i+=1



# --------------------------------------------------------------------------------------------
# Q5. Write a program to print first 10 integers and their squares using while loop. 
# i = 0
# count = 0
# while count<10:
#     print(i*i)
#     count+=1
#     i+=1






# --------------------------------------------------------------------------------------------
# Q6. Write while loop statement to print the following series: 10, 20, 30 … … 300 
# i = 10
# while i in range(301): 
#     if i < 300:
#         print(i,end=', ')
#     else:
#         print(i) # it print last no. without ','
#     i+=10
















# --------------------------------------------------------------------------------------------
# Q7. Write a while loop statement to print the following series 105, 98, 91 ………7. 
# i = 105
# while i in range(7,106):
#     if i <= 105 and i != 7:
#         print(i, end=', ')
#     else:
#         print(i)
#     i-=7




# --------------------------------------------------------------------------------------------
# Q8. Write a program to print the first 10 natural number in reverse order using while loop.
# i = 10
# while i in range(1,11):
#     print(i)
#     i-=1








# --------------------------------------------------------------------------------------------
# Q9. Write a program to print sum of first 10 Natural numbers. 
# i = 1
# sum = 0
# while i in range(1,11):
#     # print(i)
#     sum+=i
#     i+=1
# print(sum)




# --------------------------------------------------------------------------------------------
# Q10. Write a program to print sum of first 10 Even numbers. 
# i = 0
# sum = 0
# count = 0
# while i < 100:
#     if count < 10:
#         if i%2 == 0:
#             count +=1
#             sum +=i
#     i+=1
# print(sum)











#
# i=0
# sum=0
# count=1
# while i<100:
#     if count<=10:
#         if i%2==0:
#             sum+=i
#             count+=1
#     i+=1
# print(sum)

# --------------------------------------------------------------------------------------------
# Q11. Write a program to print table of a number entered from the user. 
# table = int(input ("Enter the digit for making table : "))
# i=1
# while i in range(11):
#     print(table*i)
#     i+=1








# n=int(input('enter the number:'))
# i=0
# while i<=10:
#     print(n,'*',i,'=',n*i)
#     i+=1

# --------------------------------------------------------------------------------------------
# Q12. Write a program to print all even numbers that falls between two numbers (exclusive 
# both numbers) entered from the user using while loop. 
# num = int(input ("Enter the 1st digit : "))
# num1 = int(input ("Enter the 2nd digit : "))
# i = num 
# while i in range(num,num1+1):
#     if i%2==0:
#         print(i)
#     i+=1















#
# num1=int(input('enter the number:'))
# num2=int(input('enter the number:'))
# i=num1
# count=1
# while i<=num2:
#     if count<=10:
#         if i%2==0:
#             print(i)
#             count+=1
#         i+=1


# --------------------------------------------------------------------------------------------"  IMP QUE "----------------------
# Q13. Write a program to check whether a number is prime or not using while loop. 
# A prime number can’t be divided evenly by any number except 1 and itself.(number 1 is not prime.)
# num = int(input ("Enter the Number: "))
# i = 2
# if num < i:
#     print(num, 'is not a prime no.')
# else:
#     while num%i != 0:
#         i+=1
#     if i == num:
#         print(num, ' is a prime no.')
#     else:
#         print(num,' is not a prime no.')













# --------------------------------------------------------------------------------------------
# Q14. Write a program to find the sum of the digits of a number accepted from the user. 
# num = int(input(" Enter the Number: "))
# num1 = str(num)
# i = 0
# sum = 0
# while i in range(0,len(num1)):
#     sum += int(num1[i])
#     i+=1
# print(sum)

# --------------------------------------------------------------------------------------------
# Q15. Write a program to find the product of the digits of a number accepted from the user. 
# num = int(input(" Enter the Number: "))
# num1 = str(num)
# i = 0
# product = 1
# while i in range(0,len(num1)):
#     product *= int(num1[i])
#     # print(product)
#     i+=1
# print(product)

# --------------------------------------------------------------------------------------------   ASK TO SIR
# Q16. Write a program to reverse the number accepted from user using while loop. 
# num = int(input(" Enter the Number: "))
# num1 = str(num)
# i = 0
# revnum1 = 0
# while i in range(0,len(num1)):
#     print(i)
#     # revnum1 = i//10  -- kuch aisa hi hoga 
#     # print(num1[::-1])
#     # num2 = int(num1[::-1])
#     # revnum1 = num2
#     i+=1
# print(revnum1)




# n=int(input('enter the number:'))
# i=0
# res=0
# while i<=n:
#     dig=n%10
#     res=res*10+dig
#     n=n//10
#     i+=1
# print(res)

# --------------------------------------------------------------------------------------------
# Q17. Write a program to display the number names of the digits of a number entered by 
# user, for example if the number is 231 then output should be Two Three One 
# num = int(input(" Enter the Number: "))
# num1 = str(num)
# i = 0
# out = ''
# while i in range(0,len(num1)):
#     a = int(num1[i])
#     # print(a)
#     if a==1:
#         # print('One')
#         out+='One '
#     elif a==2:
#         # print('Two')
#         out+='Two '
#     elif a==3:
#         # print('Three ')
#         out+='Tree '
#     elif a==4:
#         # print('Four')
#         out+='Four '
#     elif a==5:
#         # print('Five')
#         out+='Five '
#     elif a==6:
#         # print('Six')
#         out+='Six '
#     elif a==7:
#         # print('Seven')
#         out+='Seven '
#     elif a==8:
#         # print('Eight')
#         out+='Eight '
#     else:
#         # print('Nine')
#         out+='Nine '
#     # print(out)
#     i+=1
# print(out)







# --------------------------------------------------------------------------------------------             ask to sir --
# Q18. Write a program to print the Fibonacci series till n terms (Accept n from user) using 
# while loop. 
# The Fibonacci series is a sequence of numbers where each number is the sum of the two preceding ones. It usually starts with 0 and 1.
# num = int(input(" Enter the Number: "))
# i=0
# count = 0
# num1 = str(num)
# print(num1)
# c = [1,1]
# while i in range(num):
#     count = c[-1]+c[-2]
#     print(count)
#     c.append(count)
#     i+1
# print(c)


# --------------------------------------------------------------------------------------------
# Q19. Write a program to print the factorial of a number accepted from user. 
# num = int(input("Enter the Number: "))
# i=1
# fact=1
# while i in range(i,num+1,1):   #while i <= num:
#     # print(i)
#     fact*=i
#     i+=1
# print(fact)

# --------------------------------------------------------------------------------------------
# Q20. Write a program to check whether a number is Armstrong or not. (Armstrong number is 
# a number that is equal to the sum of cubes of its digits for example : 153 = 1^3 + 5^3 + 3^3.) 
# An Armstrong number (also called a narcissistic number) is a number that is equal to the sum of its own digits 
# each raised to the power of the number of digits.
# num = int(input("Enter the Number: "))
# num1 = str(num)
# num2 = 0
# i=0
# # print(len(num1))
# while i in range(len(num1)):
#     # print(i)
#     # print(num1[i])
#     num3 = int(num1[i])**len(num1)
#     # print(num3)
#     num2+=num3
#     i+=1
# if num2 == num:
#     print('It is a Armstrong number') 
# else:
#     print('it is not a Armstrong number')
# # print(num2)


# --------------------------------------------------------------------------------------------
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

# --------------------------------------------------------------------------------------------
# Q22. Write a program to enter the numbers till the user wants and at the end it should 
# display the sum of all the numbers entered. 
# i =1
# sum = 0
# while i>0:
#     num = int(input("Enter the Number: "))
#     sum+=num
#     i+=1
#     print(sum)


# --------------------------------------------------------------------------------------------
# Q23. Write a program to enter the numbers till the user enter ZERO and at the end it should 
# display the count of positive and negative numbers entered. 
# i =1
# count= 0
# while i>0:
#     num = int(input("Enter the Number: "))
#     if num == 0:
#         print(count)
#         break
#     else:
#         count+=num
#         print(count)
#     i+=1

# -------------------------------------------------------------------------------------------- NOT COMPLETED YET
# Q24. Write a program to find the HCF of two numbers entered from the user. 
# num = int(input("Enter the Number: "))
# num1= int(input("Enter the Number: "))
# i=1
# num2 = []
# j =1
# num3 = []
# while i<=num:
#     if num%i==0:
#         a=num//i
#         num2.append(a)
#     i+=1
    
# while j<=num1:
#     if num1%j==0:
#         a=num1//j
#         num3.append(a)
#     j+=1

# print(num2)
# ----
# print(num3)
# k=1
# while k in num2:
#     print(k)
#     k+=1

# -------
# num4 =[]
# for i in num2:
#     for j in num3:
#         if i == j:
#             # print(j)
#             num4.append(j)
# print(f'HCF of {num} and {num1} is : {max(num4)}')            

# --------------------------------------------------------------------------------------------  need to correct
# Q25. Write a program to convert Decimal to Binary.  8 -> 1000
# num = int(input("Enter the Decimal Number: "))
# i = 0
# a = [8,4,2,1]
# print(len(a))
# while i in range(0,num,-1):
#     print(i)
#     i+=1

# -------------------------------------------------------------------------------------------- need to correct 
# Q26. Write a program to convert Binary to Decimal. 

# --------------------------------------------------------------------------------------------
# Q27. Write a program to check whether a number is palindrome or not. 
#  1st method : 
# num = int(input("Enter the Number to Check It is a palindrome or not : "))
# num1 =  str(num)
# i = 0 
# while i == 0:
#     if num == int(num1[::-1]):
#         print("it is a palindrom")
#     else:
#         print("it is not a palindrom")
#     i+=1

#2nd Method : logic of tens :

# --------------------------------------------------------------------------------------------
# Q28. Write a python program  to sum the sequence:     ------   ZeroDivisionError: division by zero (error)
# 1 + 1/1! + 1/2! + 1/3! + …….. + 1/n! 
# num = int(input("Enter the Number: "))
# i = 1
# count = 1        
# while i in range(num+1):
#     fact = 1
#     # print(i)
#     fact*=i
#     # print(fact)
#     count+=(1/fact)
#     # print(count)
#     i+=1
# print(count)
# --------------------------------------------------------------------------------------------
# Q29. Write a program to accept 10 numbers from the user and display it’s average 
# i = 1
# avg1 = 0
# avg2 = 10
# while i<=10:
#     num = int(input(" Enter the no {i}: "))
#     avg1+=num
#     i+=1
# avg3 = avg1/avg2
# print(avg3)
# --------------------------------------------------------------------------------------------
# Q30. Write a program to accept 10 numbers from the user and display the largest & smallest 
# number number. 
# i = 1
# list1 =[]
# while i<=10:
#     num = int(input('Enter the Number: '))
#     list1.append(num)
#     i+=1
# list1.sort()
# # print(list1)
# print('Largest Number: ',list1[-1])
# print('Smallest Number: ',list1[0])
# # print(min(list1))

# --------------------------------------------------------------------------------------------
# Q31. Write a program to display sum of odd numbers and even numbers separately that fall 
# between two numbers accepted from the user.(including both numbers) using while loop. 

# num1 = int(input('Enter the 1ST Number: '))
# num2 = int(input('Enter the 2ND Number: '))
# i = num1
# sum_of_odd = 0
# list_of_even = []
# while i in range(num1,num2+1):
#     # print(i)
#     if i%2 != 0:
#         sum_of_odd+=i
#     else:
#         list_of_even.append(i)
#     i+=1
# print('Sum Of Odd Numbers',sum_of_odd)
# print('Separetd Even Number in list', list_of_even)

# --------------------------------------------------------------------------------------------
# Q32. Write a program to display all the numbers which are divisible by 13 but not by 3 
# between 100 and 500.(exclusive both numbers) 
# i = 100
# while i in range(i,500+1):
#     if i % 13 ==0 and i % 3 != 0:
#         print(i)
#     i+=1

# --------------------------------------------------------------------------------------------
# Q33. Write a program to print the following series till n terms. 
# 2 , 22 , 222 , 2222 _ _ _ _ _ n terms 
# i = 0 
# con = ''
# r = ''
# while i<=10: #i>=0 for n^th term
#     r = r+'2'
#     con = con + r+','
#     i+=1
# print(con)


# --------------------------------------------------------------------------------------------
# Q34. Write a program to print the following series till n terms. 
# 1 4 9 16 25 _ _ _ _ _ n terms. 
# i = 1
# a = 1
# while i<10:#i>0 for n^th term
#     print(a)
#     a+=2+i
#     i+=2

# --------------------------------------------------------------------------------------------
# Q35. Write a program to find the sum of the following series(accept values of x and n from 
# user) 
# 1 + x/1! + x2/2! + ……….xn/n! 
# num1 = int(input('Enter the nth Number: '))
# num2 = int(input('Enter the xth Number: '))
# i =1 
# count1 = 1
# fact = 1
# while i in range (i,num1+1):
#     fact*=i
#     count1 = count1 + ((num2*i)/fact)
#     # print(count1)
#     i+=1
# print(count1)

# --------------------------------------------------------------------------------------------
# Q36. Write a program to find the sum of following series : 
# x + x2/2 + ……….xn/n 
# num1 = int(input('Enter the nth Number: '))
# num2 = int(input('Enter the xth Number: '))
# i = 1
# summ = 0
# while i<=num1:
#     summ+=((num2**i)/i)
#     # print(summ)
#     i+=1
# print(summ)

# --------------------------------------------------------------------------------------------
# Q37. Write a program to find the sum of following series 
# 1 + 8 + 27 …………n terms 
# i = 1
# num = int(input("Enter the nth term: "))
# summ = 0
# while i in range(i,num+1): #i<=num:
#     summ+=(i**3)
#     # print(summ)
#     i+=1
# print(summ)


# --------------------------------------------------------------------------------------------
# Q38. Write a program to find the sum of following series: 
# 1 + 2 + 6 + 24 + 120 . . . . . n terms 
# i = 1
# num = int(input("Enter the nth term: "))
# fact = 1
# summ = 0
# while i<=num:
#     fact*=i
#     summ+=fact
#     print(summ)
#     i+=1
# print(summ)

# --------------------------------------------------------------------------------------------
# Q39. Write a program to find the sum of following series: 
# S = 1 + 4 – 9 + 16 – 25 + 36 – … … n terms 
# i = 2
# s = 1
# n = int(input("Enter the Nth Term value: "))
# while i<=n:
#     if i%2==0:
#         s+=(i*i)
#     else:
#         s-=(i*i)
#     print(s)
#     i+=1
# print(s)


# --------------------------------------------------------------------------------------------
# Q40. Write a Program to print all the characters in the string ‘PYTHON’ using while loop. 
# S= 'PYTHON'
# i=0
# while i<=(len(S)-1):
#     print(S[i])
#     i+=1

# --------------------------------------------------------------------------------------------
# Q41. Write a program to print only odd numbers from the given list using while loop.
# L = [23, 45, 32, 25, 46, 33, 71, 90] 
# i = 0
# while i<=(len(L)-1):
#     if L[i]%2!=0:
#         print(L[i])
#     i+=1


# --------------------------------------------------------------------------------------------      .....REMAINS.....
# Q42. Write a program to print all the factors of a number using while loop. 


# --------------------------------------------------------------------------------------------
# Q43. Write a python program to get the following output 
# 1—–49 
# 2—–48 
# 3—–47 
# … 
# … 
# 48—–2 
# 49—–1 

# i=1
# j=50
# while i<j:
#     print(i,'--',j-i)
#     i+=1

# --------------------------------------------------------------------------------------------
# Q44.Write a program to extract all the upper case character from the given string 
# s='EntEr the StRiNg:'
# i = 0
# while i <= len(s)-1:
#     # print(s.upper())
#     if s[i].isupper()==True:
#         print(s[i])
#     i+=1

# --------------------------------------------------------------------------------------------
# Q45.Write a Program to separate positive and negative number from a list. 
# x = eval(input('enter the list:')) #9,456,-85,-963,'hgj',8,-6,'ywh',1
# l1=[]
# po_list=[]
# ne_list=[]
# l1.extend(x)
# print(l1)
# i=0
# while i<len(l1):
#     if type(l1[i])==int and l1[i]>=0:
#         po_list.append(l1[i])
#     elif type(l1[i])==int and l1[i]<0:
#         ne_list.append(l1[i])
#     i+=1
# print('Pistive numbers: ',po_list,'\nNegative Numbers: ',ne_list)


# --------------------------------------------------------------------------------------------
# Q46.Write a program that appends the type of elements from a list. 
# n = [23, 'Python',23.98] 
# l=[]
# i = 0
# while i<len(n):
#     l.append(type(n[i]).__name__)   # only the name of the type
#     i+=1
# print(l)

# --------------------------------------------------------------------------------------------
# Q47. Write a program to fetch only even values from a dictionary. 
# dic = {'val1':10, 'val2':20, 'val3':23, 'val4':22 } 
# dic1 = list(dic.items())
# # print(dic1)
# i=0
# while i < len(dic1):
#     # print(i)
#     # print(dic1[i][1])
#     if dic1[i][1] %2==0:
#         print(dic1[i][1])
#     i+=1
 # --------------------------------------------------------------------------------------------
# Q48.Write a program to extract all the string data items from the given list only 
# if string is palindrome 
# l=['mom',12321,'ramram', 'sitatis','lkjhgf',345]
# i = 0
# while i<len(l):
#     # print(l[i])
#     if type(l[i]) == str:
#         if l[i] == l[i][::-1]:
#             print(l[i])
#     i+=1

 # --------------------------------------------------------------------------------------------
# Q49.Write a program to extract all the special characters from the given string 
# s ='drf6@#$%^&*bhj34567HJB87654*&^%$6541'
# i=0
# while i<len(s):
#     # print(s[i])
#     if not s[i].isalnum():   # not alphabet, not digit
#         print(s[i])
#     i+=1

 # --------------------------------------------------------------------------------------------
# Q50.Write a program to extract all the upper case character ,lower case 
# character ,numbers and special characters into four different output variables 
# from the given string 
# s='SDRGYdfghi8976$%^&*gdyg86&^(G&TF&TFgvgyf6tYT)'
# u =''
# l =''
# n =''
# sc=''
# i=0
# while i < len(s):
#     if s[i].isnumeric():
#         n+=s[i]
#     elif s[i].isalpha():
#         # print(s[i])
#         if s[i].isupper():
#             u+=s[i]
#         else:
#             l+=s[i]
#     else:
#         sc +=s[i]
#     i+=1
# print(u)
# print(l)
# print(n)
# print(sc)

# --------------------------------------------------------------------------------------------
# Q51.Write a program to get the following output - 
  
# -------------------------------------------------------------------------------------------- 
# Q52.Write a program to convert all the lower case charater to upper case 
# characters present in a given string 
# s='roshan is a data analyst'
# s1=''
# i=0
# while i <len(s):
#     s1+=s[i].upper()
#     i+=1
# print(s1)

# -------------------------------------------------------------------------------------------- 
# Q53.Write a program to convert all the lower case character to upper case 
# character and upper case character to lower  case character by keeping number 
# and special character as it is 

# s='roshan IS a data analyst 925345167@@#$%^&*'
# s1 =''
# i=0
# while i < len(s):
#     # print(s[i])
#     if s[i]==s[i].upper():
#         s1+=s[i].lower()
#         # print(s1)
#     elif s[i]==s[i].lower():
#         s1+=s[i].upper()
#         # print(s1)
#     else:
#         s1+=s[i]
#         # print(s1)
#     i+=1
# print(s1)


# -------------------------------------------------------------------------------------------- 
# Q54.Write a program to extract all the lower case character from the given 
# string only if its ascii value is even 

# s = "drf6@#$%^&*bhj34567HJB87654*&^%$6541"
# even_lowercase_chars = []
# i = 0
# while i < len(s):
#     char = s[i]
#     if char.islower():            # Check if character is lowercase
#         if ord(char) % 2 == 0:   # Check if ASCII value is even
#             even_lowercase_chars.append(char)
#     i += 1
# print("Lowercase characters with even ASCII values:", even_lowercase_chars)

# -------------------------------------------------------------------------------------------- 
# Q55.Write a program to get the following output 
#        input=’abcd’ 
#        output={‘a’:97,’b’:98,’c’:99,’d’:100} 
# inp='abcd'
# i=0
# d={}
# while i<len(inp):
#     # print(inp[i])
#     d[inp[i]]= ord(inp[i])
#     i+=1
# print(d)

# -------------------------------------------------------------------------------------------- 
# Q56.Write a program to get the following output 
#        input=’hello’ 
#        output={0:’h’ , 1:’e’ , 2:’l’ , 3:’l’ , 4:’o’} 
# inp='hello'
# i=0
# d={}
# while i<len(inp):
#     d[i] = inp[i]
#     i+=1
# print(d)

# -------------------------------------------------------------------------------------------- =
# Q57.Write a program to get the following output 
# input=['hai' , 89 ,3.4 , 'hello' , 90 , 'py'] 
# #        output={‘hai’:’hi’ , ‘hello’:’ho’ , ‘py’:’py’} 
# i=0
# d={}
# while i <len(input):
#     if type(input[i])==str:
#         d[input[i]]= (input[i][0]+input[i][-1])
#     i+=1
# print(d)

# -------------------------------------------------------------------------------------------- 
# Q58.Write a program to get the following output 
# input='hai hello'
# #        output=’olleh iah’ 
# inp=input.split()
# i = 0
# output =''
# while i<len(inp):
#     output=inp[i][::-1] + ' ' + output 
#     i+=1
# print(output)

# -------------------------------------------------------------------------------------------- 
# Q59.write a program to count the number of vowels present in a given string 
# s ='qwuigfdyvhbj aiosnffgtuiniajosanke'
# i=0
# count=0
# while i<len(s):
#     if s[i] in 'AEIOUaeiou':
#         # print(s[i])
#         count+=1
#     i+=1
# print(count)

# -------------------------------------------------------------------------------------------- 
# Q60.Write a program to get the following output 
# input='hai hello good morning'
# #        output={‘hai’:’a’ , ‘hello’: ‘l’ , ‘good’:’gd’ , ‘morning’:’n’} 
# i=0
# inp=input.split()
# out={}
# while i<len(inp):
#     if len(inp[i])%2!=0:
#         a=len(inp[i])//2
#         out[inp[i]]= inp[i][a]
#     else:
#         out[inp[i]]=inp[i][0]+inp[i][-1]
#     i+=1
# print(out)

# --------------------------------------------------------------------------------------------      
# Q61.Write a program to get the following output 
# input=['jiocinema.com' ,'file.py' , 'web.html'] 
# #        output=[‘com’ , ’py’ , ‘html’] 
# i=0
# out =[]
# while i<len(input):
#     inp1 = input[i].split('.')
#     out.append(inp1[1])
#     i+=1
# print(out)


# --------------------------------------------------------------------------------------------         
# Q62.Write a program to get the following output 
# input=['jiocinema.com' , 'file.py' , 'web.html' , 'amazon.com' , 'text.py'] 
# #        output={‘com’:[‘jiocinema’ , ‘amazon’] , ’py’:[ ‘file’ , ‘text’] 
# # ,  ‘html’:[‘web’]} 
# i=0
# out={}
# while i<len(input):
#     inp1= input[i].split('.')
#     # print(inp1[1])   
#     if inp1[1] in out:
#         out[inp1[1]].append(inp1[0])
#         # print(out)
#         pass
#     else:
#         out[inp1[1]] = [inp1[0]]
#         # print(out)
#     i+=1
# print(out)

# --------------------------------------------------------------------------------------------         
# Q63.Write a program to get the following output(count no of vowels) 
# input='hai hello dsfde' 
# #output={‘hai’:2 , ‘hello’:2} 
# i=0
# d={}
# inp1 = input.split()
# while i<len(inp1):
#     # print(inp1[i])
#     j=0
#     count=0
#     while j < len(inp1[i]):
#         print(inp1[i][j])
#         if inp1[i][j] in 'AEIOUaeiou':
#             count+=1
#         j+=1
#     d[inp1[i]]=count
#     i+=1
# print(d)

# -------------------------------------------------------------------------------------------- 
# Q64.Write a program to extract all the string values present in the list collection 
# only if the last character is upper case. Concatenate the extracted output using 
# ‘*’ 
# l = [' FewfDRre','CewrfgS','VTnasvHUBDUCH', 8923, 'sdhnV']
# s =''
# i=0
# while i<len(l):
#     if type(l[i])== str:
#         a=str(l[i][-1])
#         if a == a.upper():
#         # print(l[i])
#         # print(l[i][-1])
#             if s=='':
#                 s=l[i]
#             else:
#                 s= s+'*'+l[i]
#     i+=1
# print(s)

# --------------------------------------------------------------------------------------------         

# Q65.write a program to extract all the list data items present in list collection 
# only if it is having middle value , that value is integer and having even number 
# at start 
# l=['adsfg',876,3456789,'fghj',3458678,'sadf',9876,2345679,0,29087654321]
# ext_l =[]
# i=0
# while i<len(l):
#     # print(l[i])
#     if len(str(l[i]))%2 != 0:
#         # print(len(str(l[i])))
#         if type(l[i])==int:
#             print(l[i])
#             a=str(l[i])[0]
#             if int(a)%2==0:
#                 ext_l.append(l[i])
#     i+=1
# print(ext_l)

# --------------------------------------------------------------------------------------------         
 
# Q66.Write a program to get the following output 
# input= 'just looking like wow'
# #output= ‘jusT LOOKING Like a wow’ 
# i=0
# output=''
# while i<len(input):
#     if i in range(3,12,1):
#         output+=input[i].upper()
#     else:
#         output+=input[i]
#     i+=1
# print(output)


# --------------------------------------------------------------------------------------------    
# Q67.Program to find the common elements in two sets using a while loop 
# set1 = {1, 2, 3, 4, 5} 
# s1=list(set1)
# set2 = {3, 4, 5, 6, 7} 
# s2=list(set2)
# l1=[]
# i=0
# while i<len(s1):
#     # print(s1[i])
#     j=0
#     while j<len(s2):
#         # print(s2[j])
#         if s1[i]==s2[j]:
#             l1.append(s2[j])
#         j+=1
#     i+=1
# print(l1)

# -------------------------------------------------------------------------------------------- 
# Q68.Program to check if a number is a perfect number or not using while loop 
# A perfect number is a positive integer that is equal to the sum of its proper positive divisors, excluding itself.
# For example, 6 is a perfect number because its divisors are 1, 2, and 3, and 1+2+3=6.
# 6 → divisors: 1, 2, 3 → sum = 6
# 28 → divisors: 1, 2, 4, 7, 14 → sum = 28
# 496 → divisors: 1, 2, 4, 8, 16, 31, 62, 124, 248 → sum = 496
# 8128 → divisors: 1, 2, 4, 8, 16, 32, 64, 127, 254, 508, 1016, 2032, 4064 → sum = 8128

# inp1=int(input('Enter the No.: = '))
# i = 1
# count=0
# while i<inp1:
#     if inp1 % i == 0:
#         # print(i) 
#         count+=i
#     i+=1
# if count == inp1 and count != 0:
#     print(f'{inp1} is a Perfect No ')
# else:
#     print(f'{inp1} is not a Perfect No ')

# -------------------------------------------------------------------------------------------- 
# Q69.Program to find the length of the longest substring without repeating 
# characters in a given string using while loop 
# s='Hi sweets you are very talented, hardworking, and highly professional'
# s1=s.split()
# # print(s1)
# i=0
# len_sub_s = []
# while i<len(s1):
#     # print(s1[i])
#     a=''
#     j=0
#     while j<len(s1[i]):
#         if s1[i][j] not in a:
#             a+=s1[i][j]
#         j+=1
#     len_sub_s.append(len(a))
#     i+=1
# print(max(len_sub_s))
    
# -------------------------------------------------------------------------------------------- 
# Q72.Program to find the maximum and minimum elements in a tuple using while 
# loop 
# tup = (92,4,7356,54,63,7,43,5,90876543)
# i=0
# while i<1:
#     print('This is Max elements in a tuple: ', max(tup))
#     print('This is Min elements in a tuple: ', min(tup))
#     i+=1

# --------------------------------------------------------------------------------------------
# Q73.Program to find the union, intersection, and difference of two sets using while 
# loop 
# set1 = {1, 2, 3, 4, 5} 
# s1=list(set1)
# set2 = {3, 4, 5, 6, 7} 
# s2=list(set2)
# intersection=[]
# union =[]
# diffrence=[]
# i=0
# while i<len(s1):
#     # print(s1[i])
#     if s1[i] not in union:
#         union.append(s1[i])
#     if s1[i] not in diffrence:
#         diffrence.append(s1[i])
#     j=0
#     while j<len(s2):
#         # print(s2[j])
#         if s1[i]==s2[j]:
#             intersection.append(s2[j])
#         if s2[j] not in union:
#             union.append(s2[j])
#         if s2[j] in diffrence:
#             diffrence.remove(s2[j])
#         j+=1
#     i+=1
# print('Intersection: ',intersection)
# print('union: ',union)
# print('diffrence',diffrence)

# --------------------------------------------------------------------------------------------
# Q74.Program to count the number of occurrences of each character in a string using 
# a dictionary and while loop 
# a='hello everyone, kaise ho sabhi log'
# i=0
# b=list(a)
# d={}
# while i<len(b):
#     # print(b[i])
#     if b[i] not in d:
#         d[b[i]]=1
#         # print(d)
#     else:
#         d[b[i]]+=1
#         # print(d)
#     i+=1
# print(d)


# --------------------------------------------------------------------------------------------
# Q75.Write a program to remove duplicate value from collection without converting to set 
# l=[1,44,93,2,0,0,4,6,8,9,5,7,8,4,8,9,5,2,6]
# l1=[]
# i=0
# while i<len(l):
#     if l[i] not in l1:
#         l1.append(l[i])
#     i+=1
# print(l1)

# -------------------------------------------------------------------------------------------- 
# Q76.Write a program to find the length of collection without using len function 
# l=[1,0,44,93,2,0,0,4,6,8,9,5,7,8,4,0,8,9,5,2,62]
# i=0
# count=0
# while l[count:count+1]!=[]: # slice gives empty list when out of range
#     print(l[i])
#     count+=1
#     i+=1
# print(count)


# -------------------------------------------------------------------------------------------- 
# Q77.Write a program to extract all the integers from a list only if the integer is starting from 
# even number and ending as odd number and having length more than 3 
# l=[13244,24356,445,843567,9345,455,2,62,'djifdh']
# i=0
# while i<len(l):
#     if type(l[i])==int:
#         # print(l[i])
#         a=str(l[i])
#         # print(a[0])
#         if int(a[0])%2==0 and int(a[-1])%2!=0 and len(a)>3:
#             print(l[i])
#     i+=1


# -------------------------------------------------------------------------------------------- 
# Q78.Write a program to extract all the individual data items of a list if the length of extracted 
# output is more than 4 print the first value of the output else print last value of the output list 
# and add 10 to it 
# l = [10, 3.14, True, (2+3j), 'hello', [1, 2, 3], (4, 5, 6), {8, 9, 7}, {'a': 1, 'b': 2}]
# i = 0
# out =[]
# while i<len(l):
#     if type(l[i]) in (int,bool,complex,float):
#         # print(l[i])
#         out.append(l[i])
#     i+=1
# print(out)
# if len(out)>4:
#     print(out[0])
# else:
#     print(out[-1]+10)

# --------------------------------------------------------------------------------------------
         
# Q79.Write a program to get the following output 
# input1='1100101011'
# input2='0111001001'
# #output=5(to count how many positions are having same value) 
# i = 0
# j=0
# count=0
# while i<len(input1) and j<len(input2):
#     if input1[i]==input2[j]:
#         count+=1
#     j+=1
#     i+=1
# print(count)

# -------------------------------------------------------------------------------------------- 
# Q80..Write a program to get the following output 
n=[1,2,3,4,5,6] 
#        value=3 
#        output=[1,2,3][4,5,6] 
#        If value=2 
#        output=[1,2][3,4][5,6] 
# out=[]
# i=0
# k=0
# num = int(input("Enter the value: "))
# while k<len(n):
#     while i<num:
#         out.append(n[i])
#         i+=1
    # remaining ................................................................... need to complete 
#     k+=1
# print(out)
# -------------------------------------------------------------------------------------------- 
# Q81..Write a program to check weather the given number is spy number or not 
# i.e, 1*2*3=1+2+3 
# ------------------------------------------------------------------------------------------ 
# Q82.Write a program to check weather the given number is Xylem number or 
# not i.e, 1234 → 1+4=2+3 
 # -------------------------------------------------------------------------------------------- 

# Q83.Write a program to check weather the given number is phloem number or 
# not 
# I.e, 12345→ 1+5!=2+3+4 
 # -------------------------------------------------------------------------------------------- 
        
 
# Q84.Write a program to check weather the given number is neon number or not 
# i.e. 9 is number, 9**2=81→8+1=9 
# -------------------------------------------------------------------------------------------- 
         
 
# Q85.Write a program to check weather the given number is automorphic or not 
# I.e.5 is number 5**2=25 last digit of 25 is the number itself 
# -------------------------------------------------------------------------------------------- 
 
# Q86.Write a program to count number of words in the given string 
# s=input('enter the str:').split() 
# -------------------------------------------------------------------------------------------- 
         
 
# Q87.Write a program to find the length of the longest word 
# -------------------------------------------------------------------------------------------- 
# Q88.Write a program to count number of consonants in the given string 
# s=input('enter the str:') 
# -------------------------------------------------------------------------------------------- 
# Q89.Write a program to check the type of data entered by the users 
# -------------------------------------------------------------------------------------------- 
# Q90.Write a program to check weather the given tuple is palindrome or not 

# -------------------------------------------------------------------------------------------- 
# Q91.Write a program to check weather the given collection is having nested 
# collection or not 
# l=['dfg',98,'xfg98765edf#$56',[7,'fgh','df#4',67],[345,'dfghj','df']]
# i=0
# while i<len(l):
#     if type(l[i])==list:
#         print('collection is having nested collection')
#         break
#     elif i==(len(l)-1):
#         print('collection is not having nested collection')
#         break
#     i+=1

# -------------------------------------------------------------------------------------------- 
# Q92. Write a program to return the positions of vowels present in the given 
# string 
# s='warestdyfugihojpolkjnmbvngcbfvdawqewrtyuio'
# i=0
# while i<len(s):
#     if s[i] in 'AEIOUaeiou':
#         print(i)
#     i+=1
# -------------------------------------------------------------------------------------------- 
# Q93:Write a program to find length of collection without using len function 
# l=[1,0,44,93,2,0,0,4,6,8,9,5,7,8,4,0,8,9,5,2,62]
# i=0
# count=0
# while l[count:count+1]!=[]: # slice gives empty list when out of range
#     print(l[i])
#     count+=1
#     i+=1
# print(count)

# -------------------------------------------------------------------------------------------- 
# Q94.Write a program to whether the entered username  and password is correct 
# or not if not correct print enter again 

# i=0
# a={'roshan1':'roshan123', 'one45': 'baby123', '1234567':'0000000'}
# while i>=0:
#     ua = input("Enter the User Number : ")
#     if ua in a:
#         print('You User name is Correct !')
#         password = input('Enter the Password : ') 
#         if password == a[ua]:
#             print("Password Is Correct !  \n welcome to the family")
#         break
#     else:
#         print(f'You User name is InCorrect !... Try Again!')
#     i+=1
# -------------------------------------------------------------------------------------------- 
# Q95.Write a program to extract all integer data items from tuple 
# tup=(1,2,4,'fev',4354657,'hgfdfdg',4,'564gyrv')
# l=[]
# i=0
# while i<len(tup):
#     if type(tup[i]) == int:
#         l.append(tup[i])
#         # print(tup[i])
#     i+=1
# print(tuple(l))
# -------------------------------------------------------------------------------------------- 
# Q96.Write a  program to extract all the non default values from the list 
# -------------------------------------------------------------------------------------------- 
# Q97.Write a program to get the following output - 
# Input='hai hello how are you' 
# output='hai**hello**how**are**you' 
# Input1=Input.split()
# out =''
# i=0
# while i<len(Input1):
#     if i==0:
#         out+=Input1[i]
#     else:
#         out+='**'+Input1[i]
#     i+=1
# print(out)

# -------------------------------------------------------------------------------------------- 
# Q98.Write a program to reverse the given list 
# a=[1,3,2,5,7,4,6,0,9,8]
# b=[]
# i=1
# while i<=len(a):
#     b.append(a[-i])
#     i+=1
# print(b)
    
# -------------------------------------------------------------------------------------------- 
# Q99.Write a program for number game 
# import random
# i=0
# a=[1,3,2,5,7,4,6,0,9,8]
# while i>=0:
#     ua = int(input("Enter the Number B/w 0-9 : "))
#     ab = random.choice(a)
#     if ua == ab:
#         print('You Won the Game!')
#         break
#     else:
#         print(f'You Lose the Game!, Number Was {ab}... Try Again!')
#     i+=1
# -------------------------------------------------------------------------------------------- 
# Q100.Write a program to print ‘Thank you’ for n times 
# i=0
# while i>=0:
#     print('Thank You')
#     i+=1
# -------------------------------------------------------------------------------------------- 


































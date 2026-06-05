# Q1.Write a program to print the following using while loop
# First 10 Even numbers
# i=0
# count=1
# while i<100:
#     if count<=10:
#         if i%2==0:
#             print(i)
#             count += 1
#     i+=1





# Q2.First 10 Odd numbers
# i=0
# count=1
# while i<100:
#     if count<=10:
#         if i%2==1:
#             print(i)
#             count+=1
#     i+=1




# Q3. First 10 Natural numbers -
# Natural numbers are the counting numbers starting from 1, 2, 3, …
# i=1
# while i<=10:
#     print(i)
#     i+=1



# Q4. First 10 Whole numbers
# Whole numbers are natural numbers including 0 → 0, 1, 2, 3, ….
# i=0
# while i<10:
#     print(i)
#     i+=1



# Q5. Write a program to print first 10 integers and their squares using while loop.
# i=1
# while i<=10:
#     print(i**2)
#     i+=1


# Q6. Write while loop statement to print the following series: 10, 20, 30 … … 300
# i=1
# while i<=30:
#     print(i*10)
#     i+=1





# Q7. Write a while loop statement to print the following series 105, 98, 91 ………7.
# i=112
# while i>=7:
#     print(i-7)
#     i-=7




# Q8. Write a program to print the first 10 natural number in reverse order using while loop.
# i=10
# while i>=1:
#     print(i)
#     i-=1




# Q9. Write a program to print sum of first 10 Natural numbers.
# i=1
# sum=0
# while i<=10:
#
#     i += 1
#     sum=sum+i
#
# print(sum)



# Q10. Write a program to print sum of first 10 Even numbers.
# i=0
# count=0
# sum=0
# while i<100:
#     if count<=10:
#         if i%2==0:
#             count+=1
#             sum+=i
#     i+=1
# print(sum)





# Q11. Write a program to print table of a number entered from the user.
# a=int(input('enter the number:'))
# i=1
# while i<11:
#     print(a,'*',i,'=',a*i)
#     i+=1




# Q12. Write a program to print all even numbers that falls between two numbers (exclusive
# both numbers) entered from the user using while loop.
# a=int(input('enter the number:'))
# b=int(input('enter the number:'))
# i=a
# while i<b:
#     if i%2==0:
#         print(i)
#     i+=1



# Q13. Write a program to check whether a number is prime or not using while loop.
# A prime number can’t be divided evenly by any number except 1 and itself.(number 1 is not prime.)
# num=int(input('enter the number:'))
# i=2
# if num<i:
#     print(num,'is not prime')
# else:
#     while num%i!=0:
#         i += 1
#
#     if i==num:
#             print(num,'is prime')
#
#     else:
#             print(num,'is not prime')




# Q14. Write a program to find the sum of the digits of a number accepted from the user.
# a=int(input('enter the number:'))
# i=0
# sum=0
# while i<a:
#     digit=a%10
#     sum=sum+digit
#     a=a//10
# print(sum)




# Q15. Write a program to find the product of the digits of a number accepted from the user.
# a=int(input('enter the number:'))
# i=0
# product=1
# while i<a:
#     digit=a%10
#     product=product*digit
#     a=a//10
# print(product)




# Q16. Write a program to reverse the number accepted from user using while loop.
# a=int(input('enter the number:'))
# i=0
# res=0
# while i<a:
#     digit=a%10
#     res=res*10+digit
#     a=a//10
# print(res)






# Q17. Write a program to display the number names of the digits of a number entered by
# user, for example if the number is 231 then output should be Two Three One
# a=int(input('enter the number:'))
# i=0
# num=0
# while i<a:
#     digit=a%10
#     num=num*10+digit
#     if num==1:
#         digit = a % 10
#         num = num * 10 + digit
#
#         print(num,'one')
#         a=a//10
#     elif num==2:
#         digit = a % 10
#         num = num * 10 + digit
#
#         print(num,'two')
#         a=a//10
#     elif num==3:
#         digit = a % 10
#         num = num * 10 + digit
#
#         print(num,'three')
#         a=a//10
#     elif num==4:
#         digit = a % 10
#         num = num * 10 + digit
#
#         print(num,'four')
#         a=a//10
#     elif num==5:
#         digit = a % 10
#         num = num * 10 + digit
#
#         print(num,'five')
#         a=a//10
#     elif num==6:
#         digit = a % 10
#         num = num * 10 + digit
#
#         print(num,'six')
#         a=a//10
#     elif num==7:
#         digit = a % 10
#         num = num * 10 + digit
#
#         print(num,'seven')
#         a=a//10
#     elif num==8:
#         digit = a % 10
#         num = num * 10 + digit
#
#         print(num,'eight')
#         a=a//10
#     elif num==9:
#         digit = a % 10
#         num = num * 10 + digit
#
#         print(num,'nine')
#         a=a//10
#
# --------------------------------------------------------------------------------------------------------
# i=0
# while i<10:
#     print(i)
#     i+=1
#     if i==5:
#         break








# for i in range(1,11):
#     print(i)
#     if i==4 or i==9:
#      continue



# i=0
# while i<20:
#     print(i)
#     if i==4:
#         pass
#     i+=1





# for i in range(1,10):
#     print(i)


#
# def lest():
#     a=[1,10,19,14,38,95]
#     li=[]
#     for i in range(0,len(a),2):
#         if a[i]%5==0:
#            li=li+a[i]
#         print(li)
# lest()


# a=9
# print(bool(a))
# print(type(a))




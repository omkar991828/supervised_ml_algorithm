# '''a='how all are alive '
# o/p={'how':'woh','all':'lla','are':era','alive':'evila'}'''
#
# a = 'how all are alive '
# words = a.split()
# d = {}
# for w in words:
#     d[w] = w[::-1]
# print(d)
#
#
#
#
# '''y=[10,49,9.2,6.2,90,100,90.9]
# o/p=int_sum=[]
# float_sum=[] '''
#
#
# y = [10, 49, 9.2, 6.2, 90, 100, 90.9]
# int_sum = []
# float_sum = []
# for i in y:
#     if type(i) == int:
#         int_sum.append(i)
#     else:
#         float_sum.append(i)
# print( 'sum of integer number',int_sum)
# print( 'sum of float number',float_sum)
#
#
#
#
# '''a='@ish!c@ean#'
# fetch all the special character '''
#
# a = '@ish!c@ean#'
# out = []
# for i in a:
#     if not i.isalnum():
#         out.append(i)
# print(out)
#
#
#
#
# '''wap to print all the even no which are multiple of 5 and palindrome 1 to 100 '''
# for i in range(1, 101):
#     if i % 2 == 0 and i % 5 == 0:
#         s = str(i)
#         if s == s[::-1]:
#             print(i)
#
#

#
#
#
#
#
#
# '''a='power star'
# o/p={'power':5,'star':4 '''
#
#
#
# a = 'power star'
# w = a.split()
# d = {}
# for i in w:
#     d[i] = len(i)
# print(d)
#
#



'''prime number'''

# n=int(input('enter the number:'))
# out=[]
# for i in range(1,n+1):
#     if n%i==0:
#         out.append(i)
# if len(out)==2:
#     print(n,'is a prime number')
# else:
#     print(n,'is not a prime number')





'''wap dieserium number '''

# num = int(input("Enter a number: "))
# temp = num
# digits = list(str(num))
# sum = 0
# for i in range(len(digits)):
#     sum += int(digits[i]) ** (i + 1)
# if sum == num:
#     print(num, "is a Disarium Number")
# else:
#     print(num, "is NOT a Disarium Number")


'''wap spy number'''


# n=int(input('enter the number:'))
# sum=0
# mul=1
# dumb=n
# for i in range(n):
#     digit=n%10
#     sum+=digit
#     mul*=digit
#     n//=10
# if mul==sum:
#     print(dumb,'is a spy number')
# else:
#     print(dumb,'is not spy number')








# #WAP TO CHECK WHETHER THE NUMBER IS 10
#
# '''a=int(input('enter the number'))
# if a==10:
#     print('number is 10')
#
# #WAP TO CHECK WHEHTR THE NUMBER IS GREATER THAN 5 AND LESS THAN NUMBER 10
# b=int(input('enter the num'))
# if b>5 and b<10:
#     print('greater then 5 and less then 10')
#
#
#
# #WAP TO CHECK THE STRING LENGTH GREATER THAN THREE
#
# c=input('enter the massage')
# if len(c)>3:
#     print("c is grewter then 3")

# #wap a program to check wethewr the enter the number is having 4 digit or not
#
# n=int(input('enter the number'))
# if n>=1000 and n<=9999:
#     print('number is four digit')
#
#
# #WAP TO CHECK WETHER THE GIVEN NUMBER IS DIVISIBle BY BOTH 7 AND 5
# v=int(input('enter the num '))
# if v%7==0 and v%5==0:
#     print('v is divisible by 5 and 7')
#
# #WAP TO CHECK WETHER ENTER CHARACTER VOWEL OR  NOT
#
# char=input('enter the charcter')
# if char in'aeiou' or char in 'AEIOU':
#     print('char is vowel')

# #wap CHECK WETHER THE ENTER CHAR IS UPPER CASE OR NOT
# #c=input('enter the char')
# if c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
#   # print('c is upper case')
#
#
#
# # #WAP TO CHECK WEITHER THE GIVEN DATA IS MUTABLE OR IMMUTABLE
# # u=eval(input('enter the data'))
# # if type(u) in [list, set, dict]:
# #    print('data is mutable')
# # else:
# #    print('data is immutable')
#
#
#    # WAP TO CHECK THE ENTER DATA IS INDIVIDUAL OR COLLECTION DATATYPE
#
# # n=eval(input('enter the valeu'))
# # if type(n) in [int,float,complex,bool]:
# #    print('data is individual dATATYPE')
# # else:
# #    print('data is collection datatype')
#
#
#
# #WAP TO CHECK WETHER STRING WILL CONTAIN MIDDILE VALUE OR NOT
#

# s=eval(input('enter the string'))
# if len(s)%2==0:
#    print('string have middile')
# else:
#    print('string have not middile')

#
#
#    #WAP TO CHECK WETHER TWO VALUes ARE SAME ADDRESS OR NOT
#    #
#
#
#
#
#
#
# b=eval(input('enter the value'))
# c=eval(input('enter the value'))
# if id(b)==id(c):
#    print('same memmory location')
#
# else:
#    print('different memory location')


#
#
# #WAP TO CHECK WETHER IN A GIVEN LIST FirST VALUE IS INT OR NOT
# v=input('enter the datA')
# if type([v][0])==int:
#    print('data is integer')
# else:
#    print('data is not int')





#WAP TO CHECK WETHER TWO VALUES INSIDE A LIST HOMOGENIOUS
# m=eval(input('enter the value'))
# if type(m[0])==type(m[1]):
#    print('data is homoginious')
# else:
#    print('data is hetrogenious')




#WAP WETHER THE GIVEN NUMBER IS MULTIpLy OF 10 OR NOT
# b=int(input('enter the value'))
# if b%10==0:
#    print('number is multiple of 10')
# else:
#    print('number is not multiple of 10')


#WAP TO CHECK WETHER A GIVEN STRING IS PELENDROM(REVERSE STRING IS EQUAL)
# a=(input('enter the string'))
# if a[::]==a[::-1]:
#    print('string is pelendrum')
# else:
#    print('string is not plendrum')


#WAP TO CHECK WETHER THE ENTER STRING LEN IS GREATER THAN 5 OR NOT IF IT IS GREATER THAN 5 PRINT HELLO
#ELSE PRINT NORMAL STRING

# t=input('enter the string:')
# if len(t)>5:
#    print(t)
# else:
#    print('string is not len greater than 5')



#WAP TO CHECK WETHER THE GREATEST NUMBER IN NUMBER A B AND C

# a=int(input('enter the value of a:'))
# b=int(input('enter the value of b:'))
# c=int(input('enter the value of c:'))
# if a>b and a>c:
#    print('a is greater number')
# elif b>a and b>c:
#     print('b is greater number')
# else:
#     print('c is greater number')





#WAP TO CHECK digit of number

# n=int(input('enter the number'))
# if len(str(n))==1:
#     print('single digit number')
# elif len(str(n))==2:
#     print('double digit number')
# elif len(str(n))==3:
#     print('triple digit number')
# else:
#     print(len(str(n)))


#WAP TO CHECK WATHER THE GIVEN POINTS ARE LAYING IN WHICH QUADINATE
# n=int(input('enter the number of 1:'))
# m=int(input('enter the number of 2:'))
# if n>0 and m>0:
#     print('  first quardinate')
# elif n>0 and m<0:
#     print('first are possitive and sec are negative')
# elif n<0 and m>0:
#     print('first is negative and sec is possitive')
# else:
#     print('both are negative')




    #WAP TO CHECK WATHER STUDENT HAS PASS IN FIRST GRADE SECOND GRADE AND THIRD OR FAIL

# a=int(input('enter the marks:'))
# if a>=30 and a<50:
#       print(a,'third grade *')
# elif a>=50 and a<75:
#       print(a,'second grade **')
# elif a>=75 and a<=100:
#       print(a,'first grade ***')
# else:
#       print(a,'student are fail')







#WAP to check wether the last char of the string as an ascii value between 97-102 print string and 102-110 print first
#and last char and 110-122 print reversr of the string
# s=input('enter the string:')
# if ord(s[-1])>97 and ord(s)<=102:
#     print(s)
# elif ord(s)>102 and ord(s)<110:
#     print(s[0],s[-1])
# elif ord(s)>110 and ord(s)<122:
#     print(s[::-1])
# else:
#     print('empty')





#WAP TO CHECK WETHER THE DATATYPE OF THE ENTERD DATA

# b=eval(input('enter the data'))
# if type(b)==int:
#     print('data is integer')
# elif type(b)==str:
#     print('data is string')
# elif type(b)==complex:
#     print('data is complex')
# elif type(b)==boolean:
#     print('data is complex')
# elif type(b)==list:
#     print('data is lisr')
# elif type(b)==dict:
#     print('data is dict')
# elif type(b)==set:
#     print('data is set')








#WAP  CONVERT IF THE ENTER CHAR IS LOWER CASE CONVERT UPPERCASE

# a=input('enter the string:')
# y= char(ord(a[0]))
# print(y)












#WAP ON FIZZ BUZZ WHERE IF THE NUMBER IS DIVISIBLE BY BOTH 7 AND 5 PRINT FIZZ BUZZ IF ONLY DIVISIBEL
#BY 5 PRINT FIZZ IF IT IS DIVISIBLE BY 7 PRINT BUZZ

# c=int(input('enter the value-:'))
# if c%5==0 and c%7==0:
#     print('FIZZ BUZZ')
# elif c%5==0:
#     print('FIZZ')
# elif c%7==0:
#     print('BUZZ')













#NESTED IF STATEMENT

# WAP TO PRINT LAST VALUE OF LIST ONLY IF IT IS PALINDROME STRING AND STARTING WITH THE VOWEL CHARACTER
# a=eval(input('enter the list:'))
# if type(a[-1])==str:
#     if a[-1]==a[-1][::-1]:
#         if a[-1][0] in 'AEIOUaeiou':
#             print('last element in the list is palindrome string and starting with vowel')
#         else:
#             print('last element in the list is a palingrme but not stating with vowel')
#     else:
#             print('last element in list is not a palindrome string')
# else:
#             print('last element in the list is not string')



# # WAP TO PRINT REVERSE STRING AND IT STARTS FROM WITH VOWEL AND ENDING WITH CONSONATS AND IT CONTAIN MIDDILE VALUE
# a=input('enter the string:')
# if a[0] in 'AEIOUaeiou':
#     if a[-1] not in 'aeiouAEIOU':
#         if len(a)%2!=0:
#             print(a[::-1])
#         else:
#             print('it can not contain middile value')
#     else:
#         print('it can not contain consonts at last ')
# else:
#     print('it can not contain vowel at start ')









#WAP TO PRINT ALL THE VALUE PRESENT INSIDE THE EVEN INDEX INSIDE A TUPLE IF THE LEN OF THE TOUPLE
#IS ODD AND THE FIRST VALUE INSIDE A TUPLE IS INTEGER
# b=eval(input('enter the tuple value:'))
# if len(b)%2==1:
#     if type(b[0])==int:
#         print(b[::2])
#     else:
#         print('it is not integer')
# else:
#     print('its even len')







#WAP TO PRINT middile value of the string
# a="praveen"
# print(a[len(a)//2])









#WAP MIDDLE CHAR OR THE STR IF IT IS A UPPERCASE CHAR
# a=input('enter the string:')
# if len(a)%2!=0:
#     if 'A'<= a[len(a)//2] <='Z':
#         print(a[len(a)//2])
#     else:
#         print('string is not in uppercase')
# else:
#     print('len is  even of the string')








#WAP TO CHECK GREATER NUMBER GIVEN 4 NUMBER
# a=int(input('enter the val1:'))
# b=int(input('enter the val2:'))
# c=int(input('enter the val3:'))
# d=int(input('enter the val4:'))
# if a>b:
#     if a>c:
#         if a>d:
#             print('a is greatest number')
#         else:
#             print('d is greatest number')
#     elif c>d:
#         print('c is greatest number')
#     else:
#         print('d is greatest number')
# elif b>c:
#     if b>d:
#         print('b is greatest number')
#     else:
#         print('d is greatest number')
# elif c>d:
#     print('c is greatet number')
# else:
#     print('d is greatest number')






# a=int(input('enter the number:'))
# b=int(input('enter the number:'))
# c=int(input('enter the number:'))
# d=int(input('enter the number:'))
# if a>b:
#     if a>c:
#         if a>d:
#             print(a,'is greatest number')
#         else:
#             print(d,'is greatest number')
#     elif c>d:
#         print(c,'is greatest number')
#     else:
#         print(d,'is greatest number')
# elif b>c:
#     if b>d:
#         print(b,'is greatest number')
#     else:
#         print(d,'is greatest number')
# elif c>d:
#     print(c,'is greatest number')
# else:
#     print(d,'is greatest number')




# a=int(input('enter the a number:'))
# b=int(input('enter the b number:'))
# c=int(input('enter the c number:'))
# d=int(input('enter the d number:'))
# if a>b:
#     if a>c:
#         if a>d:
#             print(a,'is greatest number')
#         else:
#             print(d,'is greatest number')
#     elif c>d:
#         print(c,'is greatest number')
#     else:
#         print(d,'is greatest number')
# elif b>c:
#     if b>d:
#         print(b,'is greatest number')
#     else:
#         print(d,'is greatest number')
# elif c>d:
#     print(c,'is greatest number')
# else:
#     print(d,'is greatest number')
#










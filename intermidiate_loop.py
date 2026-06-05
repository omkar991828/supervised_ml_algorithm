#BREAK

# for i in range(1,11):
#     if i==5:
#         break
#     print(i)


# for i in range(1,14):
#     print(i)
#     break



# for i in range(1,15):
#     if i==10:
#         print(i)
#         break





# for i in range(1,15):
#     print(i)
#     if i==1:
#         break



# a='ramsaheb'
# u=input('enter')
# for i in a:
#     if i==u:
#         print(i)
#     break

'''compairing number'''
from email.utils import specialsre

# n=50
# while True:
#     u=int(input('entewr the number:'))
#     if n==u:
#         print('number is found')
#         break
#     elif u>n:
#         print('number is greater than guessed number')
#     elif u<n:
#         print('number is lesser than guessed number')


# a='omkar'
# b='yadav'
# while True:
#     c=input('enter the username')
#     d=input('enter the password')
#     if a==c and b==d:
#         print('succesfulluy login')
#         break
#     else:
#         print('wrong password')











# for i in range(1,11):
#     if 1==5 and i==6:
#         break
#     print(i)





# for i in range(1,11):
#     if 1==5 or i==6:
#         break
#     print(i)






# for i in range(1,11):
#     break
# print(i)







# for i in range(1,11):
#     print(i)
#     if i==4:
#         break




'''continue'''

# for i in range(1,11):
#     print(i)
#     if i==4:
#         continue


# for i in range(1,41):
#     if i==5:
#         continue
#     print(i)


# for i in range(1,41):
#     if i==5 or i==15:
#         continue
#     print(i)





# for i in range(1,41):
#     if i==5 and i==6:
#         continue
#     print(i)



# a=[]
# for i in range(1,15):
#     if i%2==0:
#         print(i)
#         a.append(i)
#         continue





# b=''
# a=input('enter the string')
# for i in a :




# for i in range(1,11):
#     if i==4:
#
#         continue
#     print(i)




# for i in range(1,11):
#     if i==4 or i==5:
#         continue
#     print(i)






# for i in range(1, 11):
#         if i == 4 and i == 5:
#             continue
#         print(i)




# for i in range(1,11):
#     if i == 4:
#         continue
#     print(i)

'''split function---it is use to split the string value and char into substing'''
# s='she is not make up girl'
# print(s.split())





# a=('100','hir','tilak')
# print(a.split())'''error'''



'''split function work only string datatype and op give in the form of list data type


syntax--var.split()

var.split(char)

by default split() will take space () as argument default val'''


# s='she is not make up girl'
# print(s.split('s'))  # o/p--['', 'he i', ' not make up girl']
# print(s.split())




# z='hii hello how are your'
# print(z.split())
# print(z.split('o'))
# print(z.split('o',1))
# print(''.join(z))


# v='ganesha is a greate god'
# print(v.split())
# print(v.split('o'))
# print(v.split('g'))
# print(v.split('g',2))
# print(''.join(v))


# f='she feels happy seeing the moon'
# print(f.split())
# print(f.split('e'))
# print(f.split('e',1))
# print(''.join(f))


# g='all student are python expert'
# print(g.split())
# print(''.join(g))





'''join()--- it is a inbuilt fun used to join the splitted collection
syntax===glue sting.join(char)'''

# g='all student are python expert'
# print(g.split())
# print(''.join(g))

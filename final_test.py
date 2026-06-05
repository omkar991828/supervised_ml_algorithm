# Program to validate username and password
# 1
# user_name = input("Enter username: ")
# password = input("Enter password: ")
#
# if user_name == "Python":
#     if password == "Python masters":
#         print("Login successful! Welcome to Facebook.")
#     else:
#         print('Invalid password')
# else:
#     print("Invalid username . Try again.")

# ------------------------------------------------------------------------------------------
#3
# wap to print both upper and lower case character alphabate using while loop

# i = 65
# print("Uppercase alphabets:")
# while i <= 90:
#     print(chr(i), end=" ")
#     i += 1
# print("\n\nLowercase alphabets:")
# j = 97
# while j <= 122:
#     print(chr(j), end=" ")
#     j += 1





# ---------------------------------------------------------------------------------------

# 4
# wap to create a dictionary and print the character and its Ascii  values pair (using for loop)

# s = 'hello world'
# d = {}
# for ch in s:
#     d[ch] = ord(ch)
# for key, val in d.items():
#     print(key, ":", val)

# -----------------------------------------------------------------------------------------------
# wap to print the count of alphabets and number and space in the given string
# s='india got the independence in the year 1947'



# s = 'india got the independence in the year 1947'
# alpha = 0
# num = 0
# space= 0
# for o in s:
#     if o.isalpha():
#         alpha += 1
#     elif o.isdigit():
#         num += 1
#     elif o.isspace():
#         space += 1
# print("Alphabets:", alpha)
# print("Numbers:", num)
# print("Spaces:", space)



# ---------------------------------------------------------------------------------
# 6
# wap to check elements inside the collection are even or odd if it is
# even make it square of that number , if it is odd make it as cube of that numbers
#     l=[2,3,5,1,7,2,3]

# l = [2, 3, 5, 1, 7, 2, 3]
# res = []
# for n in l:
#     if n % 2 == 0:
#         res.append(n ** 2)
#     else:                # odd
#         res.append(n ** 3)
# print(res)


# --------------------------------------------------------------------------------------------

# 7
# wap to remove repeated values and return in set
# l=[2,3,4,2,5,6,2,3]


# l=[2,3,4,2,5,6,2,3]
# print(set(l))

# -----------------------------------------------------------------------------------------
# 8
# wap to create a dictionary keys by talking from list, values are square of that key
# l=[2,3,4,1,6,2,7,8,4]



# l = [2, 3, 4, 1, 6, 2, 7, 8, 4]
# d = {}
# for k in l:
#     d[k] = k * k
# print(d)

# -------------------------------------------------------------------------------------------------
#9
# write a function to find the largwest of three  numbers
# 3,7,2


# def largest(a, b, c):
#     if a >= b and a >= c:
#         return a
#     elif b >= a and b >= c:
#         return b
#     else:
#         return c
# print("Largest number is:", largest(3, 7, 2))

# ----------------------------------------------------------------------------------------
#10
# wap a to create a dicionary word and reverse word pair for example example key should be word and value shuld be reverse of the word
# s='tomorrow is weekend and non-veg special

# s = 'tomorrow is weekend and non-veg special'
# d = {}
# words = s.split()
# for w in words:
#     d[w] = w[::-1]
# print(d)
# ---------------------------------------------------------------------------------------

# 11

# wap ro return the key of a dictionary using lambda function
# a={'hello':'sony','how':'are','you':'bye'}

# a = {'hello': 'sony', 'how': 'are', 'you': 'bye'}
# key = lambda d: list(d.keys())
# print(key(a))


# ----------------------------------------------------------------------------------------------
# 12

# wap to check list element are palindrome or not
# l=['nayana','kayak','mom','school','bag','dad'] usind lambda function


# l = ['nayana', 'kayak', 'mom', 'school', 'bag', 'dad']
#
# palindrome = lambda w: w == w[::-1]
#
# for r in l:
#     if palindrome(r):
#         print(r, " Palindrome")
#     else:
#         print(r," Not Palindrome")


# ----------------------------------------------------------------------------------------
# 13
# wap to return only possitive values in the list
# m=[-5,-6,9,-34,90,-28,78,100,89,45,-65]

# m = [-5, -6, 9, -34, 90, -28, 78, 100, 89, 45, -65]
# positive = [t for t  in m if t > 0]
# print(positive)



# ------------------------------------------------------------------------------
# 14
# wap to print the name which is starting with vowel in the given list
# names=['agra','banglore','mumbai','pune','indore','isha','eshwar','surat'] using if conditon





# names = ['agra','banglore','mumbai','pune','indore','isha','eshwar','surat']
# for name in names:
#     if name[0] in 'aeiou':
#         print(name)


# ---------------------------------------------------------------------------------------------
# 15
# wap to get the following output s='HaiheLlO'
# o/p={'H':72,'L':76,'O':79}


# s = 'HaiheLlO'
# d = {}
# for h in s:
#     if h.isupper():
#         d[h] = ord(h)
# print(d)

# ---------------------------------------------------------------------------------

# 16

# wap to create a dictionary where character should act as key and value should be ascii of the character
# a='python'

# a = 'python'
# d = {}
# for k in a:
#     d[k] = ord(k)
# print(d)


# ----------------------------------------------------------------------------------------------
# wap to create a class called as company, create 3 generic/class member and 4 specific member
# for 3 object and also create 3 object method


# class Company:
#     company_name = "HCL com"
#     location = "varanasi"
#     gst_number = "GSTIN1234"
#     def __init__(self, emp_id, emp_name, emp_role, emp_salary):
#         self.emp_id = emp_id
#         self.emp_name = emp_name
#         self.emp_role = emp_role
#         self.emp_salary = emp_salary
#     def display_employee(self):
#         print("Employee ID:", self.emp_id)
#         print("Employee Name:", self.emp_name)
#         print("Role:", self.emp_role)
#         print("Salary:", self.emp_salary)
#         print()
#
#     def company_details(self):
#         print("Company Name:", Company.company_name)
#         print("Location:", Company.location)
#         print("GST Number:", Company.gst_number)
#         print()
#
#     def update_salary(self, new_salary):
#         self.emp_salary = new_salary
#         print(f"Updated Salary for {self.emp_name}:", self.emp_salary)
#         print()
# obj1 = Company(101, "Omkar", "Developer", 45000)
# obj2 = Company(102, "Rahul", "Tester", 35000)
# obj3 = Company(103, "Sneha", "Manager", 70000)
#
# obj1.display_employee()
# obj2.display_employee()
# obj3.display_employee()
# obj1.company_details()
# obj1.update_salary(50000)
#
#-----------------------------------------------------------------------------------------
if statement
-----------
--> if condition becomes true, then it will execute inside block of code
-->Incase it becomes false,then it will never enter into inside block
eg
--
age = 19
if age>=18:
    print('eligible to vote')


a = 90
b = 78
if a>b:
    print(a)


if-else
-------
--> else for if statement is a fall-back statementg,incase if condition is false then else block will execute
eg
--
age = 15
if age>=18:
    print(f'your {age} eligible to vote')
else:
    print(f'your {age} you have to wait {18-age}')


elif

----
--> elif statement is used to check more conditions
--> more possible conditions
eg
--
a = 90
b = 780
c = 670
if a>b and a>c:
    print(a)
elif b>a and b>c:
    print(b)
else:
    print(c)

eg
--
num = 7
num_2 = 67
user_opt = int(input('enter \n1.add \n2.sub \n3.mul \n4.pow: ')
if user_opt == 1:
    print(num + num_2)
elif user_opt == 2:
    print(num - num_2)
elif user_opt == 3:
    print(num * num_2)
else:
    print(num ** num_2)


nested if
-------
--> if inside an if statement is called nested if
eg
--
app_details = {'pin':1234}
import random
user_pass = int(input(' enter your app password: '))
otp = random.randint()
if user_pass == app_details['Pin']:
    print('password is correct')
    print(otp)
    user_otp = int(input('enter 4 digit OTP: '))

    if user_otp == otp:
        print('welcome to the app')
    else:
        print('incorrect otp')
else:
    print('password is incorrect')



for statement
-------------
--> for loop is used to iterate over a seequence or iterable datatypes
-->in for loop the starting variable is known as instance variable
eg
--
nums = [12,3,5,78]
for num in nums:
    print(num)


else in for
-----------
--> unlike if-else,else block in for statement is executed after completed of all iterations
eg
--
nums = 'python'
for num in nums:
    print(num)
else:
    print('for ended')

nums = [1,2,3,4,5,6,7,8]
for num in nums:
    print(num)
    if num == 3:
        break
    

nums = [1,2,3,4,5,6,7,8]
for j in val:
    if j % 2 == 0:
        print(f'{j} is even')
    else:
        print(f'{j} is odd')

break
-----
-->the break is used to stop iteration based on the condition

continue
--------
--> the continue is a keyword used to skip the current iteration based on the condition
eg
--
nums = [1,2,3,4,5,6,7]
for num in nums:
    if num == 4:
        continue
    print(num)

pass
----
-->A pass is called as space holder, that is used after statements like(if,for,else) not to raise any error
eg
--
for j in range(1,11):
    if j == 15:
        print(j)
    else:
        pass

assert
------
--> assert is a keyword used to check the condition,incase the condition is false,it will raise the error(Assertion error)\
eg
--

age = 15
assert age >= 18, 'not eligible to vote'
print('your eligible to vote')


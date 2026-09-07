'''
tokens
------
-->tokens are the small unit in the python..

1.Identifier
-------------
-->Identifier is a variable or function or class
variable


2.Keywords


--
def display():
    name = 'yashu'
    print(name)
    display()
   
2.global variable
-----------------
-->A variable that is defined outside the function call and it can be access anywhere throughout the program
eg
--
a=90
print(a)
def display():
    print(a)
display()
print(a)


num='python'
print(type(num))
add_(4,5)

class
class details:
    pass

per_1=details

2.
Keywords
------------
-->Keywords are already saved in python for an specified reason to run..
eg
--
if
else
for
while
return
print

3.literals
---------
-->literals are the datatypes that need to be stored in variables...
num=25
name='yashu'




4.operator




---------
+,-,=,

name='yashu'



statements
-------
-->statements are the instructions given to the program...

num=90
age=2
if age>=18:
    print(age)



comments
---------
-->once comments are open the lines inside will never execute in python
file

1.single line(#)
------------------
-->used to comment only one line
eg
--
age=20
if age>=18:#this check age is greater or equal
print(age)


2.multi-line(''' ''',""" """)
------------------------------
-->used to comment more than one line


variables rules
--------------
bad ways
-------
-->can't use number at 1st position
-->can't use special char anywhere
-->can't use space
-->keywords
eg
--
2num=90
$num=89
n um=78
if=67
-->
good ways
---------
-->small letters and cap letters,(_)under
eg
num1=25
num2=29
yashu_yarabala=90

a={'name':'yashu',
   'AC num':'57896432'}
b={'yarabala',
  ' AC num':345678219'}

 SBI_yashu_details={'name':'yashu,
                    'AC_num:'57896432'}
ICICI_yaraabala_details={'name':'yarabala',
                         'AC_num:345678219'}

num=90
print(num)

num_1,num_2=56,89
print(num_3)
print(num_2)

swaping of two variables
a,b=45,67
print('a'=a)
print('b'=b)
a,b=b,a

'''


datatypes&conversions 
--------------------
Numeric datatype
--------------
-->Float and integer is called as numeric datatype

float
-----
-->A number which contains decimal values,we call it as a float datatype
eg
---
price=56.89

Integer(int)
-----------
--->A normal number without any decimal values
eg
---
num=89
num2=6


String
------
-->string is a sequence of char that are enclosed in
'',"",""
-->string is immutable
eg
--
any_='Python is a language'
all_='Ab,.&[)-+'

3.List
--------
-->List is a collection of different datatypes
-->and it is represented by[]that are seperated by ,
-->insided the list we call it as items
-->list is mutable
eg
--
any_=[1,'Python',[5,6]]
print(type(any_))




4.Tuple
-------
--->Tuple is a collection of different datatypes enclosed
in () and those are seperated by,
-->Tuple is immutable
eg
--
nums=(1,89.67,'Python',[3,4],(8,9))


5.Dictionary
----------
---->Dictionary is a collection of key:value pairs, keys and values
are seperted by :
---->key and value pair is call it as a item
---->and this items are seperated by ,
---->Dictionary is represented by using {}
---->in key place we can use immutable datatypes
---->in values we can use any datatype
eg
--
data={1:2,
        'naame':'yashu',
        (2,3):'tuple'}
print(data_)


6.set
------
-->sei is a collection of unique elements and set can't allow any
duplicate values inside it......
-->set is represented by {} and the elements are seperated by ,
eg
--
an={1,2,3}
print(an)



tpyeconversion
-------------
float-->int,str
eg -->int()
--
price=45.78
print(int(price))



integer--->float,str
eg-->float()
---
num=78
print(float(num))

-->str()

'''num=78
con_=str(num)
print(type(con_))


string-->int,float
'''
--
do='10'
print(int(dO))

-->float()
do='10.89'
print(float(do))


list-->tuple,string
eg-->tuple()
'''
nums=[1,2,3,4]
print(tuple(nums))


-->str()

'''


tuple-->list
eg-->list()
all_=(5,6,7)
print(list(all_))


set-->tuple,list
eg-->tuple()
all_={5,6,7}
print(tuple(all_))



dictionary-->list
eg--->dict()

details=[('name','yashu'),('edu','degree')]
print(dict(details))


concatination
------------
-->The + will behave two ways for numeric it works normally
and for other datatypes string,list,tuple it concatinate


Operators
----------
-->The operators are used to perform operations in variables
and the values...

1.Arithmetic operators
----------------------
+,-,*,/,//,%

+-->to add the values
'''
num=25
num_2=9
print(num+num_2)

-->to subtract the values
'''
num=9
num_2=3
print(num-num_2)

*-->multiply the values
'''
a=5
y=9
print(a*b)

-->float
'''
v=8
m=9
print(v%m)

2.Assignment operators
----------------------
=,+=,-=,*=,%=,/=

+= -->is a increment operator
'''
a=0
print(a)
a += 1
print(a)

-=  -->is a decrement operator
'''
a=4+1
b=5-1

*= -->
'''
c=7
c*=2
print(c)

3.Comparison operator
---------
==,=>,=<,<,>,
num = 9
num_2 = 13
print(num >= num_2 and num <= 10)# 9 >= 13  and 9 <= 10
print(num <= num_2 and num <= 10)# 9 <= 13 and 9 <= 10

4.logical operators
-------------------
and(both the conditions shoukd be true)
or(either one is true or one is false)
not(reverse the condition)

5.Identity operators
--------------------
is
is not
a = [1,2]
b = [1,2]
print(id(a))
print(id(b))
print(a is not b)

6.Membership operators
-------------------
-->in
not
nums = 'python is language'
print('y in nums')
print('a not in nums')

7.Bitwise operators
---------
5 --> 0101
3 --> 0011
1 --> 0001


& --> Bitwise and 
print(5 & 3)

| --> bitwise or 
print(5 | 3)
5 --> 0101
3 --> 0011
7 --> 0111

^ --> bitwise XOR
5 --> 0101
3 --> 0011
6 --> 0110


7 --> 0111
4 --> 0100
0011

>> -->Right shift
5 --> 0101
1 --> 0001
0001

<< -->Left shift
5 --> 0101
10 --> 1010
0010




input formatting
---------
integer --> int(input())

num = int(input('Enter a number: '))
a= int(input('Enter a integer: '))


float
----
b= float(input("Enter any deccimal: "))
print(b+7)



string
'''

so = input("Enter a string: ")
print(type(so))


list --> 1 2 3 -->[1,2,3]
'''
nums = list(map(int,input('Enter some numbers: ').split()))
print(nums)



tuple --> 
'''
nums = tuple(map(int,input('Enter some numbers: ').split()))
print(nums)


set -->
'''


data_ = eval(input('enter: '))
print(type(data_))


data_ = float(input('enter: '))
print(type(data_))

'''
name = 'yashu'
age = '20'

print('My name is ',name,'age is',age)
print('Hello!',name)

print(f'My name is {name} and I am {age} years old')

print('my name is %s and Im %d years old' %(name,age))





Strings
------
Operations
------
1.Indexing
'''

-->Indexing is used to get char that you looking to access
Types
1.Positive indexing
-------------------
Positive Indexing starts from 0 index
syntax --> print(variable_name[index_position])
eg
--
text = 'python'
print(text[3])


2.Negative indexing
---------------
Negative Indexing starts from -1 index
syntax --> print(variable_name[negative index position])

'''
text = 'python'
print(text[-2])




len()
-----
--> len() is built-in function that is used get number of char present in the string
syntax --> len(variable_name)
eg
--
txt = 'python is a programming language')
print(len(txt))


slicing()
-------
--> This is used to access the particular part from the string
syntax --> variable_name[start:end]
eg
--
txt = 'python is a programming language'
print(txt[12:])
print(txt[:23])
print(txt[12:13])

txt = 'stack'
rev  = txt[::-1]

upper()
------
--> used to convert all small char into cap
eg
--
txt = 'python is a program'
print(txt.upper())


lower()
-----
--> used to convert all cap into small
eg
--
txt = 'python is a programming language')
print(txt.lower())

count()
------
-->
eg
--
txt = 'python is programming language'
print(txt.count(1,'substring'))

indexing
----
positive --> 0
negative --> -1

so = [1,2,3,4,'python']
print(so[-1][-3])

len()
-----
--> the function is used to find the number of items present inside list
syntax --> len(variable_name)
eg
--
data = ['python',[1,2,(90,'details',[67,0]),(78,'student')]]
print(len(data))

slicing
-------
-->
eg
--
data = [1,2,3,4,5,6,7]
print(data[2:6])

eg
--
a = [1,2]
b = [3,4]
print(a+b)

Methods
-------
append()
-----
-->append method will add new items into list at last index position

syntax --> variable_name.append(item)
eg
--
ay = [25,29]
print(ay)
ay.append(30)
print(ay)


extend()
-------
--> extend() will add the items into a list at last index position,but it will give each value as  one index inside
list
syntax --> variable_name.extend(items)
eg
--
go = [1,2]
go.extend('python')
print(go)

pop()
----
--> pop() is used to remove items from the list and it will delete based on the index position
eg
--
m = [ 1,2,3,4,'python']
m.pop(5)
print(m)




remove()
-------
--> remove() will delete items based on the value given init..

syntax --> variable_name.remove(value)
eg
--
m = [5,12,25,'python']
m.remove(5)
print(m)


Tuple
-----
--> Tuple is a collection of different datatypes that separated by , and represented by ()
--> It is immutable
--> we can pass a tuple values and that can be asign to the variables,but should match same number variables and values inside the tuple

eg
--
k = (1,'Python',[3,4],(7,9))
print(k[1][1])


index()
------
--> if item is not present in the tuple , it will raise value error
eg
--
t = (1,'Python',[3,4],[7,9]))
print(t.index('python'))

name , age = ('yashu',21)
print(name)
print(age)

max()
----
--> used to find out the max value from the tuple
eg
--
so = (9,89,67,25)
print(max(so))

min()
----
--> used to find out the least value from the tuple
eg
--
so = (25,29,2,90)
print(min(so))


count()
-----
-->used to count an item present in the tuple
eg
--
so = (57,30,6,89,6)
print(so.count(6))


set
---
--> set is unordered collection of elements
--> no duplicate allowed in the set
--> set is represented by {}
eg
--
nums = {1,2,3,2}
print(nums)




operations
----------
union()
-------
--> the union() will combine two set into a single set
syntax --> set_1.union(set_2) or set_1 | set_2
eg
--
data_ = {1,2,3,4}
nums = {5,6}
print(data_.union(nums))
print(data_ |  nums)

intersection()
------------
-->this will gives us the common elements from both sets
syntax --> set_1.intersection(set_2) or set_1 & set_2
eg
--
data = {1,2,3,4}
nums = {4,5,6}
print(data.intersection(nums))
print(data & nums)


difference()
----------
--> it will display the different elements from set_1,but not the set_2 elements
syntax --> set_1.difference(set_2) or set_1 - set_2
eg
--
data_ = {1,2,3,4}
nums = {4,5,6}
print(nums - data)
print(nums.difference(data_))


symmetric difference()
---------------------
--> different elements from the both
syntax --> set_1.symmetric_difference(set_2) or set_1 ^ set_2
eg
--
data = {1,2,3,4}
nums = {3,4,5,6}
print(nums ^ data)
print(data_.symmetric_difference(nums))



methods
-------
add()
-----
--> add() method will add only one element at a time
syntax --> set.add(element)
eg
--
data = {1,2,3,4}
print(data)
data.add(7)
print(data)


update()
-------
--> we can add more one elements by using update method
syntax --> set.update([elements]) or set_1.update(set_2)
eg
--
data = {1,2,3,4}
nums = {4,5,6}
print(data)
data.update([8,9])
print(data)
data.update(nums)
print(data)


remove()
-------
--> remove method will delete the given element from the set,if the element is not present in the set,it will raise error
syntax-->set.remove(element)
eg
--
data = {1,2,3,4}
data.remove(2)
print(data)

discard()
--------
-->it will delete the values but it never throws any error even the element not inside the set
syntax--> set.discard(element)
eg
--
data = {1,2,3,4}
data.discard(7)
print(data)
data.dicard(2)
print(data)

clear()
------
--> the method is used to delete all elements ffrom the set and it will return empty set
syntax --> set.clear()
eg
--
data = {1,2,3,4}
print(data)
data.clear()
print(data)

dictionary
----------
--> dictionary is a collection of key : value pair
--> key must be unique and it should be immutable datatype(int,str,tuple)
--> dictionary is represented in {}
eg
--
details = {1:2,
           'name': 'yashu',
           (1,2):[1,2]}

Accessing
--------
--> dict can access by calling key,we will get value from that key
syntax -->dict['key']


-->get() method is also used to get the value from that key
syntax--> dict.get(key)
eg
--
data = {'name':'yashu'
        'balance':7000,
        'adr':135467821}
print(data.get(2))

update()
-------
--> method is used to update a key,incase if the key is not present inside dict then it add that key:value
syntax --> dict.update({key:value})

-->There is another way to update a key
syntax --> dict[key] = value
eg
--
data_  ={'name':'yashu'
         'balance':5000,
         'adr':1245778680,
         'panc':'GPXTJG6754',
         }
print(data_)
data_['AC'] = 1234567890
data_.update({'name':'ramya'})
data_.update({'ATMPIN':5678})
print(data_)
              

values()
-------
--> values() method is used to get all the values from the dict
syntax --> dict.values()
eg
--
data_ = {'name':'yashu',
         'balance':6000,
         'adr':123456789,
         }
print(data_.values())


keys()
----
--> keys()method is used to get all the key from the dict
syntax --> dict.keys()
eg
--
data_ = {'name':'yashu'
         'balance':3000,
         'adr':123456789'
         }
print(data_.keys())


items()
-------
--> The method will get the key:value separated from the dict
syntax --> dict.items()
eg
--
data_ = {'name':'yashu',
         'balance':2000,
         'adr':1234678,
         }
print(data_.items())

clear()
------
--> clear() method is used to del all data from dict
syntax -->dict.clear()
eg
--
data = {'name':'yashu',
        'balance':7000,
        'adr':34567890,
        }
print(data.clear())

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
--------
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

functions
---------
--> The function is a block of code that can be executed only when is called....
--> A function start with def keyword and the line called as definition line,where we can define a function name
--> And if we want to execute the program in the function,need to call with the function name define at def line

syntax
------
def fun_name(parameters):
    pass
fun_name(arguments)
    
eg
-->
def add_(a,b):
    print(a+b)
add_(5,6)


Arguments
---------
Positional Arguments
--------------------
-->The arguments should be same at def line and calling ,incase if they are not same number will raise an error
eg
--
def add_(a,b):
    print(a+b)
add_(5,7)

default arguments
-----------------
--> The default arguments where the function will only consider the data at calling,even though data present at def line
eg
--
def feb_(num,num_2):
    print(num+num_2)
feb_([1,3],[5,6])


keyword arguments
-----------------
--> Keyword arguments are sending arguments in a pair(a=2),and the pass order is not consider...
eg
--
def data_(age,name,batch,location):
    print(name)
    print(age)
    print(batch)
    print(location)
data_(name='yashu',age=20,location='vizag',batch=6)


Variable length argument
------------------------
-->Adding a (* call it as args) before a variable at parameters we can pass tuple of arguments and can be access with indexing
eg
--
def all_(*name):
    print(name)
all_('yashu','ramya')


Keyword length arguments
------------------------
-->Adding a (** call it as kargs) before a variable at parameters we can pass tuple of arguments and can be access with indexing
eg
--
def details(**data_):
    print(data_.values())
details(name='yashu',age=20,location='vizag',batch=6)

return
------
--> return keyword is used inside the function, once the return is executed means it will get back to calling with return values
eg
--
def all_(a,b):
    return a-b
print(all_(7,9))

scope of variables
------------------
1.local variable
----------------
--> A variable is defined inside the function call it as a local variable,where the variable can only access within that function.
eg
--
def display():
    name = 'yashu'
    print(name)
    display()
   
2.global variable
-----------------
-->A variable that is defined outside the function call and it can be access anywhere throughout the program
eg
--
a=90
print(a)
def display():
    print(a)
display()
print(a)

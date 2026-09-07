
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
-->set is a collection of unique elements and set can't allow any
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

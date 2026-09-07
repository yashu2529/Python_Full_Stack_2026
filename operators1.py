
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
print(a*
 
--> float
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
print('a not in nums)

7.bitwise operators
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

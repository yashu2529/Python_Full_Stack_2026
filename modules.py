Modules
-------
--> A module is a python file(.py) that written using function,variables,
operators,etc...


1.built-in modules
------------------
--> The modules are developed by the programmers and those comes with installation
eg
--
1.math
------
eg
--
import math
print(math.pow(*2,3))

2.os
-----
eg
--
import os
print(os.getcwd())

3.sys
-----
eg
--
import sys
print(sys.path)
print(sys.version)


4.randam
--------
eg
--
import random
print(random.randint(1000,9999))

2.user-defined modules
--


importing specific function from the module
syntax --> from module import function
eg
--
from yasaswini import add_
print(add_(90,7))


using alias name
----------------
syntax --> import module as  alias name
eg
--
import  yasaswini as yashu
print(yashu.add(1,9))


math
----
'''
import math
print(math.pi)
print(math.ceil(4.3))
print(math.floor(5.6))
print(math.sin(2))
print(math.cos(5))
print(math.pow(2,3))

'''
import random
print(random.randint(1,100))
print(random.randrange(1,100))
color = ['red','blue','green','white','black']
print(random.choice(color))
random.shuffle(color)
print(color)


'''

import platform
print(platform.python_version())
print(platform.system())
print(platform.platform())
print(platform.processor())



'''
import collections
data_ = ['banana','apple','banana','orange']
print(collections.Counter(data_))
all_ = collections.Counter(data_)
print(all_.most_common())


from collections import defaultdict
data_ = defaultdict(list)
data_['Python'].append('yashu')
data_['java'].append('raju')
data_['java'].append('ramya')
print(data_)


''
from datetime import datetime
today = datetime.today()
print(today.month)
print(today.day)
print(today.year)
print(today.hour)
print(today.minute)



)

''
from datetime import datetime
now = datetime.now()
print(now.strftime('%d-%m-%y'))
print(now.strftime('%H:%M:%S'))
print(now.strftime('%a'))


'''
import random
attempt_ = 3
num = random.randrange(1,100)
while attempt_ > 0:
    game_ = int(input('enter a number between 1 and 100: '))
    if game_ == num:
        print("Your guess is correct")
        break
    else:
        attempt_ -= 1
if attempt_ == 3:
    print('Price money is 500')
elif attempt_ == 2:
    print('Price money is 200')
elif attempt_ == 1:
    print('Price money is 100')
else:
    print('Better luck next time')



''
import itertools
a = itertools.count(45)
print(next(a))
print(next(a))
b = itertools.repeat('python',6)
for j in b:
    print(j)

c = itertools.cycle(['python','java','C'])
for j in c:
    print(j)
        
'''
import itertools

n = itertools.chain([1,2,3],[4,5,6])
print(list(n))




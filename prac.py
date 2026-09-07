num=9
num_2=5
print(num != num_2)# 9 != 5
print(num == num_2)# 9 == 5
print(num > num_2)# 9 > 5
print(num < num_2)# 9 < 5




num=10
num_2=9
print(num >= num_2)
print(num <= num_2)







num = 9
num_2 = 13
print(num >= num_2 and num <= 10)# 9 >= 13  and 9 <= 10
print(num <= num_2 and num <= 10)# 9 <= 13 and 9 <= 10




num = 45
num_2 = 45
print(id(num))
print(id(num_2))
print(num is num_2)





a = [1,6]
b = [1,6]
print(a == b)
print(a is b)




a = [1,2]
b = [1,2]
print(id(a))
print(id(b))
print(a is not b)




nums = ('python is language')
print('y in nums')







text = 'stack'
print(text[3])

a = 'yashu'
print(a[2])


text = 'python'
print(text[2])
print(text[-2])




text = 'python is a programming language'
print(text[17])
print(text[-15])

len

txt = 'python is a programming language'
print(len(txt))



txt = 'python is a programming language'
print(txt[12:31])
print(txt[23:])





txt = 'yashu'
rev = txt[::-3]




txt = 'python is a progarm'
print(txt.upper())




txt = 'PYTHON'
print(txt.lower())


txt = 'python is a programming language'
print(txt.replace( 'python','java'))



txt = 'python is a programming language'
print(txt.split('7'))




txt = 'python is a language'
print(txt.count('o',2,8))

txt = 'My name is yashu'
print(txt.count('a',5,11))

text = 'yashu'
print(text.upper())



text = ' nature is green'
print(text.split('5'))



txt = 'she is a good person'
print(txt.replace('she','he'))



txt = 'codegnan instistute '
print(len(txt))


txt = 'yasaswini'
print(txt[4])





so = [1,2,3,4,'python']
print(so[-1][-3])





all = [12,[1,'python',[1,4],(78,[6,7])],['java',78]]
print(all[1][3][1])



data = ['python',[1,2,(90,'details',[67,0]),(78,'student')]]
print(data[1][2][1][2])

data = ['python',[1,2,(90,'details',[67,0]),(78,'student')]]
print(len(data))





data = [56,2,33,94,5]
print(data[2:5])



so = [25,29]
print(so)
so.append(31)
print(so)
so.append(45)
print(so)



go = [1,2]
go.append(56)
print(go)
go.extend('python')
print(go)


a = [67,29,]
a.extend('yarabala')
print(a)


m = [9,5,2,3,'python']
m.pop(3)
print(m)


m = [29,25,4,7,'python','java']
m.remove(4)
print(m)




k = (1,'Python',[3,4],(7,9))
print(len(k))



name , age =('yashu',21)
print(name)
print(age)




so = (28,13,78,28,56)
print(so.count(28))




so = (67,89,45,34)
do = (45,34)
print(so + do)








data = {1,2,3,4}
nums = {4,5,6}
print(nums.difference(data))


data ={1,2,3,4}
nums = {4,5,6}
print(data)
data.update([8,9])
print(data)
data.update(nums)
print(data)



data = {1,2,3,4}
data.remove(2)
print(data)



data = {1,2,3,4}
data.discard(7)
print(data)
data.discard(2)
print(data)


data = {1,2,3,4}
data.clear()
print(data)




data_ = {'name':'yashu',
        'balance':7000,
        'adr':1234567890,
        'PANC':'SRXU7890R',
         }
print(data_)
del data_['balance']
print(data_)
data_.clear()
print(data_)




age = 19
if age>=18:
    print('eligible to vote')



a = 90
b = 78
if a>b:
    print(a)




age = 15
if age>=18:
    print(f'your {age} eligible to vote')
else:
    print(f'your {age} you have to wait {18-age}')







nums = [12,3,5,78]
for num in nums:
    print(num)
else:
    print('for ended')




nums = [1,2,3,4,5,6,7]
for num in nums:
    print(num)
    if num == 3:
        break



val = [1,2,3,4,5,6,7,8]
for j in val:
    if j % 2 == 0:
        print(f'{j} is even')
    else:
        print(f'{j} is odd')
''''


nums = [1,2,3,4,5,6]
for num in nums:
    if num == 4:
        continue
    print(num)



for j in range(1,11):
    if j == 15:
        print(j)
    else:
        pass






num = 4
while num < 5: # 4< 5
    print(num)
    num += 1



'''

ran_ = int(input('enter a number: '))
for j in range(1,ran_+1):
    if j % 2 != 0:
        print(f'{j} is odd')



nums = [45,64,33,22]
for j in nums:
    if j % 2 == 0:
        print(f'{j} is even')
    else:
        print(f'{j} is odd')
    

  

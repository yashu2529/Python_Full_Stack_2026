List comprehension
------------------
-->list comprehension is the shortest form  of syntax to create a new list
syntax
--> [expression loop condition]
[expression condition else loop]
eg
--

'''
old_ = (1,2,3,5,8)
new_ = {i  for i in old_}
print(new_)


nested comprehension
--------------------
--> using list comprehension generating list inside list
eg
--
any_ = [[i*j for i in range(1,6)] for j in range(1,10)]
print(any_)

of = [[1,2,3],
      [4,5,6],
      [7,8,9]]
data_ = [num for i in of for num in i]
print(data_)


generator
---------
--> A generator is a special function which generates one value at a time
eg
--
def all_():
    for j in range(1,10):
        yield j
j = all_()
print(next(j))





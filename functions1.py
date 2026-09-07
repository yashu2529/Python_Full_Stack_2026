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

)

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
-----------------------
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


# categories of functions
# User-defined/custom functions
# These are functions we create on our own 
def add():
    num1, num2 = 20,30

add()    
# pre-defined funftions
print()
# pre-defined functions are functions that come with python so we dont need to define them we just call upon them to
# another name for pre defined functions is in built functions 
# in both functions a static can be dynamic or static
# static functions are funtions that will always give you the same exact value whenever called upon eg int(), float(), string
# the pop and the append are the most typical static functions
# dynamic functions
def sub(num1, num2):
    print(num1 - num2)

sub(20,30)
sub(50,10)
# dynamic functions are functions that will give you different results when you call them
# define dynamic functions basing on arithmetic 
# this is for addition
def add(num1, num2):
    print(num1 + num2)
add(22,33)
add( 17,25)

# this is the multiplication
def mult(num1, num2):
    print(num1 * num2)
mult(25,50)
mult(12,15)

# this is the modulus division
def div(num1, num2):
    print(num1 % num2)
div(40,20)
div(60,30)

#this is floor division
def floor(num1, num2):
    print(num1 // num2)
floor(20,2)
floor(50,10)

# this is the exponetial
def exp(num1, num2):
    print(num1 ** num2)
exp(30,15)
exp( 10,20)




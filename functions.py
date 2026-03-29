# a function is a named,block of code that performs a specific task
def add():
    num1, num2 = 20, 10
    print(num1 + num2)
# a function would be ignored until its called upon
add()
def even():
    for number in range(10):
         if number % 2 == 0:
            print(number)
even()
def odd():
    for number in range(10):
         if number % 2 != 0:
           print(number)
odd()
# function is a self contained block of code,meaning any variable with in the function can't be accessed outside the function eg
num3 = 10
def my_stuff():
    num1, num2 = 30,50
    print(num1 + num2 + num3)
my_stuff()
#print(num1)
# otherwise, the variables in a function are private or local to only the function
def my_input():
    name = input("Please enter your name")
    print(name)
my_input()

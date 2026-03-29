# Data types are categories of values we store in the memory
# 1 numeric eg int, float, complex
# 2 string
# 3 sequence eg list, tuple, and range
# 4 mapping eg dictionary
# 5 boolean 
# 6 set
# integers(int) are whole numbers from 0 to any number
my_num = 200
print (type(my_num))
# a float is any number with a decimal point eg 0.0
my_num = 200.0
print(type(my_num))
# let my_num = 200; or var my_num = 200; if it's for c language, you would say int my_num = 200;
num1 = 2+3j
#string
# a string is a collection of characters eg our names., any values in quotes is what we call a string.
name = "Vanessa"
my_num = "200"
# the process of creating a variable is called declaring
# the process of giving a value to a variable is called initializing or assigning.
# in python we declare and initialize once or at the same time.
# sequence datatype
# sequence are variables that can store more than one value.
# a list is a variable that can store more than one value at a time that is it can store any datatype
# a list is identified by square brackets 
numbers = []
numbers2 = [5, 10 , 15]
print(name)
print(type(numbers2))
print(numbers2)
print(numbers2[0])
print(numbers2[1])
print(numbers2[2])
print(numbers2[-1])
print(numbers2[1] + numbers2[-1])
my_stuff = ["Vee", 10 ,20 ,[40, 60]]
print(my_stuff[3][0])
print(my_stuff[-1][-2])
animals = ["cat", "dog",["fish","shark",["rat","duck",["donkey"]]]]
print(animals[2][2][0])
print(animals[-1][-1][-2])
print(animals[2][2][2][0])
print(animals[2][2][1])
print(animals[2][0])
print(animals[2][1])
name = "Vanessa"
school = "Seroma"
best_subject = "Entrepreneurship"
print("My name is " + name + " I study at " + school + " and I like "+ best_subject)
num1 = 10
num2 = 5
total = (num1 + num2)
print(total)
# list continued
my_stuff.append(1000)
print(my_stuff)
my_stuff.pop()
print(my_stuff)
#tuple is like a list, it takes on more than one value of any list.It is identified by parenthesis() and are indexed however they are imutable
my_tuple = (2,4,6,8)
print(my_tuple[3])
print(my_tuple)
#Mapping is a collection of values that are identified by their own keys or custom keys eg.dictionary
car = {"name":"Benz", "model":"2026", "color":"Black"}
print(car.keys())
print(car.values())
#below I'm updating our dictionary with the same key but different values
car["name"] = "Bentley"
car["model"] = "2027"
car["color"] = "silver"
print(car.values())
# a set is a datatype with an unordered unique values.It is mutable
my_things = {10,20,20,10,20}
print(my_things)
my_things.add(50)
print(my_things)
my_things.discard(10)
print(my_things)
#intersection
set1 = {1,2,3,4}
set2 = {3,4,5,6}
print(set1 & set2)
#union of sets
print(set1 | set2)
#difference / #set1 only
print(set1 - set2)
#asymetric difference / set1 only & set2 only
print(set1 ^ set2)




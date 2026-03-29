# An operator is a symbol or character that tells a computer what to do with a value
# = assignment operator
# an operant is what an operator works upon eg. any value
# we have six categories of operators in python ie
# arithmetic operators (mathematical operators)
# assignment operators
# comparison operators
# logical operators
# special operators
# bit-wise operators
# additional
# arithmetic(mathematical)
num1, num2 = 10, 20
print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2)
#floor division
# we use this when we want to get an integer without a float.
print(num1 // num2)
#exponatial operation/ giving powers to an integer.
print(num1 ** num2)
# %(modulo operator) takes on the remainder after division.
print(num1 % num2)
# Assignment operators we use to store a value in a memory or variable
name = "Vanessa"
# another assignment operator is called additional assignment
# additional operator
num1 += 2
print(num1)
num2 += 4
print(num2)
num1 -= 4
print(num1)
num1 *= 8
print(num1)
num1 /= 8
print(num1)
num1 //= 2
print(num1)
num1 //= 3
print(num1)
num2 //= 40
print(num2)
# all mathematical operators can be used for assignment
# comparison operator ==(equal to)
print(num1 == num2)
# !=(not equal to)
print(num1 != num2)
print(num1 >= num2)
print(num1 <= num2)
print(num1 > num2)
print(num1 < num2)
#logic operators
print((num1 < num2) and (num2 > num1)) #both conditions have to be true
print(num1)
print(num2)
print((num1 > num2) or (num1 < num2)) # for or one one of the conditions should be true
print(not True)
print(not False)
#special operators(identify and membership)
#identify operators (is and is not)
print(num1 is not num2)
print(num1 is num2)
#membership operators (in and is not in)
name = "Vanessa"
print("l" in name)
print("V" in name)
print("x" in name)
number = 5
# outer if statement
if (number >= 0):
    print('number is greater than 0')
    # inner if statement
    if number == 0:
        print ('number is 0')
        #inner else statement
    else:
     print('number is positive')
# outer else statement
else:
    print('number is negative')

Vanessa = 22
if (Vanessa >= 25):
    print ('false')
elif Vanessa <= 21:
    print('false')
else:
    print('older')
Irene = 30
if Irene <= 31:
   print('true')
elif Irene == 30:
   print('true')
else:
   print('prime_youth')
height = 100
if height <= 90:
    print('medium_height')
elif height >= 150:
    print('very_tall')
else:
    print('long')
beauty = 100
if beauty <= 100:
    print('right')
elif beauty == 100:
    print('beautiful')
else:
    print('woman')
     

      






    






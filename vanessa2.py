# Write down steps with code examples that you can use and follow in calculating someone's net pay after.
# Calculating net pay
# Net pay is the amount of money an employee remains with after all taxes are removed from what he / she originally earned.
# Therefore the originally earned money is what we call the gross pay.This is the money an employee gets first before taxes or expenses are removed from it.

# Eg. A taxi driver earns 200000 and pays tax of 0.1 

# function for a gross_pay
def gross_pay():
    return 200000
# This is the amount of money a taxi driver has before any taxes are deducted.

# function for tax
def tax():
    return gross_pay() * 0.1

print(tax())
# Here we multiply the tax percentage with the gross pay to print out the tax value

# function for net pay
def net_pay():
    return gross_pay() - tax()

print(net_pay())
# Here we subtract the gross_pay from the tax to get the net_pay result.


# Eg.2 An employee is paid 2000000 and has to pay taxes ie PAYE 0.4 and NSSF 40000
# function for salary
def salary():
    return 2000000
# This is the total amount of salary earned before any deductions are made.

# function for tax
def tax():
    return salary() * 0.4 + 40000

print(tax())
# This is where we deduct the taxes from the gross pay which we call the return salary()

# function for net_pay
def net_pay():
    return salary() - tax()

print(net_pay())
# The net_pay is the amount an employee gets after all taxes are removed or deducted from it.

# Eg.2 a street vendor earns 45000 per day with expenses of stock, transport, license and packaging

# this is the function for gross_pay
# the money earned on a daily without reducing it for any expense

def gross_pay():
    return 45000

# this is the function for expenses
# the expenses deducted after collecting the gross_pay

def expenses(stock, transport, license, packaging):
    return stock + transport + license + packaging

print(expenses(10000, 2000, 4000, 1000))

# this is the function for net_pay
# this is the amount of money you remain with after taking of all expenses from your salary

def net_pay(gross_pay, expenses):
    return gross_pay - expenses

print(net_pay(45000, 17000))
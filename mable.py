# welcome message
def mobile_money():
   print("Welcome to mobile money")
mobile_money()

# options
def options():
   print("1.Send Money")
   print("2.Buy Airtime")
   print("3.Check Balance")
options()
# end session
def endSession():
    user_input = int(input("Enter 0 to go back to main menu or 00 to end "))
    if user_input == 0:
        options()
 # send money
def sendMoney():
   phone_number = int(input("Please enter your phone number eg. 077: "))
   print(phone_number)
   amount = int(input("please enter your amount :"))
   if amount > 50000:
        print("Insufficient funds")
   else:
        print(f"You have sent {amount} to {phone_number}")
        endSession()
# buy airtime
def buy_airtime():
   airtime = int(input("Please enter amount of airtime: "))
   if airtime < 500:
      print("Minimum airtime is 500")
   else:
        print("Airtime purchased successful")
        endSession()

# checkbalance
def check_balance():
      print("Your balance is 50,000 UGX")
      endSession()
# user_choices
user_choice = int(input("choose an option: "))
if user_choice == 1:
 sendMoney()

elif user_choice == 2:
  buy_airtime()

elif user_choice == 3:
  check_balance() 
  
else:
   print("Invalid option selected")
       




    








   
   

    







from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu() # Create an instance of the Menu class

money_machine = MoneyMachine() # Create an instance of the MoneyMachine class

coffee_maker = CoffeeMaker() # Create an instance of the CoffeeMaker class

is_on = True # Set a variable to keep the program running until the user decides to turn it off

while is_on:# Start a loop that will continue until the user decides to turn off the machine
    options = Menu().get_items() # Get the available options from the Menu class and store them in a variable
    choice = input(f"What would you like? ({options}): ")# Prompt the user to input their choice of coffee and store it in a variable
    if choice == "off":
        is_on = False
    elif choice == "report":# If the user inputs "report", call the report method of both the coffee maker and money machine instances to display the current status of the machine and the money collected
        coffee_maker.report()# Call the report method of the coffee maker instance to display the current status of the machine
        money_machine.report()   # Call the report method of the money machine instance to display the current amount of money collected
    else:
        drink = menu.find_drink(choice) # Use the find_drink method of the Menu class to get the details of the chosen drink and store it in a variable
        if(coffee_maker.is_resource_sufficient(drink)) and money_machine.make_payment(drink.cost):# Call the is_resource_sufficient method of the coffee maker instance to check if there are enough resources to make the chosen drink
            coffee_maker.make_coffee(drink) # If there are enough resources and the payment is successful, call the make_coffee method of the coffee maker instance to make the drink
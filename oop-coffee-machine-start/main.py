from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

def start_coffee_machine():
    #money = 0
    machine_running = True

    coffee = CoffeeMaker()
    coffee_menu = Menu()
    money = MoneyMachine()

    while machine_running:

        options = coffee_menu.get_items()

        user_choice = input(f"What would you like? {options}")

        if user_choice == "report":
            coffee.report()
            money.report()
        elif user_choice == "off":
            machine_running = False
        else:
            drink = coffee_menu.find_drink(user_choice)

            if coffee.is_resource_sufficient(drink):
                if money.make_payment(drink.cost):
                    coffee.make_coffee(drink)

start_coffee_machine()
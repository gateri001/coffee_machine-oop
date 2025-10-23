from menu import Menu, MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine



menu = Menu()
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()
menu_item = MenuItem

machine_on = True
while machine_on:
    choice = input(f"what would you like? {menu.get_items()}: ")
    if choice != "off" and choice != "report" and choice != "latte" and choice != "cappuccino" and choice != "espresso":
        print("invalid choice")
    else:
        if choice == "off":
            machine_on = False
        elif choice == "report":
            # print report
            coffee_maker.report()
            money_machine.report()
        else:
            drink = menu.find_drink(choice)
            if coffee_maker.is_resource_sufficient(drink) and money_machine.make_payment(drink.cost):
                coffee_maker.make_coffee(drink)

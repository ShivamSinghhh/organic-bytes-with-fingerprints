from coffee_maker import CoffeeMaker
from menu import Menu
from money_machine import MoneyMachine

menu = Menu()
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()

is_machine_on = True

while is_machine_on:
    options = menu.get_items()
    choice = input(f"What would you like ? ({options}) : ").lower()

    if choice =="off" or choice =="exit" : 
        is_machine_on = False

    elif choice == "report":
        coffee_maker.report()
        money_machine.report()
    else :
        drink = menu.find_drink(choice)
        if coffee_maker.is_resource_sufficient(drink):
            money_machine.make_payment(drink.cost)
            coffee_maker.make_coffee(drink)
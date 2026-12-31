from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

my_menu=Menu()
coffee=CoffeeMaker()
money_machine=MoneyMachine()

is_machine_on=True
while is_machine_on==True:
    print("Welcome to the Coffee Maker!")
    drink=input(f"What would you like? {my_menu.get_items()}")
    if drink=="off":
       is_machine_on=False
    elif drink=="report":
        coffee.report()
        money_machine.report()
    else:
        user_coffee=my_menu.find_drink(drink)
        sufficient=coffee.is_resource_sufficient(user_coffee)
        while sufficient==True:
            price=user_coffee.cost
            sufficient=False
            payment=money_machine.make_payment(price)
            while payment==True:
                coffee.make_coffee(user_coffee)
                payment=False







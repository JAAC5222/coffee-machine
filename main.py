from decimal import Decimal

MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "milk": 0,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

profit = 0
# Print report
def print_report():
    print(f"Water: {resources["water"]}ml\n"
    f"Milk: {resources["milk"]}ml\n"
    f"Coffee: {resources["coffee"]}g\n"
    f"Money: ${profit}\n")

# Check if resources are enough
def available_resources(option):
    missing = ''
    if resources["water"] < MENU[option]["ingredients"]["water"]:
        missing = "water"
    elif resources["milk"] < MENU[option]["ingredients"]["milk"]:
        missing = "milk"
    elif resources["coffee"] < MENU[option]["ingredients"]["coffee"]:
        missing = "coffee"
    else:
        return True

    print(f"Sorry, there is not enough {missing}")
    return False

# Process coins
def process_coins():
    quarters = int(input("How many quarters? "))
    dimes = int(input("How many dimes? "))
    nickles = int(input("How many nickles? "))
    pennies = int(input("How many pennies? "))
    total = (Decimal(quarters) * Decimal('0.25') +
             Decimal(dimes) * Decimal('0.10') +
             Decimal(nickles) * Decimal('0.05') +
             Decimal(pennies) * Decimal('0.01'))
    if total >= MENU[choice]["cost"]:
        remainder = total - Decimal(MENU[choice]["cost"])
        if remainder > 0:
            print(f"Here is ${remainder} in change.\n")
            return remainder
        else:
            print("\n")
            return 0
    else:
        print("Sorry, that's not enough money. Money refunded.\n")
        return 0


# Make coffee
def make_coffee():
    resources["water"] -= MENU[choice]["ingredients"]["water"]
    resources["milk"] -= MENU[choice]["ingredients"]["milk"]
    resources["coffee"] -= MENU[choice]["ingredients"]["coffee"]
    print(f"Here is your {choice}☕. Enjoy!\n")

while True:
    choice = input("What would you like? (espresso, latte, cappuccino): ")
    if choice == "off":
        break
    elif choice == "report":
        print_report()
    else:
        if available_resources(choice):
            profit += process_coins()
            make_coffee()

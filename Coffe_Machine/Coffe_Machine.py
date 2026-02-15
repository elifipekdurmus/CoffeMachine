
class CoffeeMachine( resources):
    def __init__(self, resources):
        self.resources = resources
        self.profit = 0
        self.open = False
def open(self):
    self.open = True
    print("Welcome to the Coffee Machine!")
def report(self):
    print(f"Water: {self.resources['water']}ml")
    print(f"Milk: {self.resources['milk']}ml")
    print(f"Coffee: {self.resources['coffee']}g")
    print(f"Money: ${self.profit}")
    
def is_resource_sufficient(self, drink):
    for item in drink['ingredients']:
        if drink['ingredients'][item] > self.resources[item]:
            print(f"Sorry there is not enough {item}.")
            return False
    return True

def make_drink(self, order):
    for item in order['ingredients']:
        if order['ingredients'][item] > self.resources[item]:
            print(f"Sorry there is not enough {item}.")
            return False
        self.resources[item] -= order['ingredients'][item]
    self.profit += order['cost']
    print(f"Here is your {order['name']}. Enjoy!")
    
def clean(self):
    self.resources = 0
    print("The coffee machine has been cleaned and reset to initial resources.")

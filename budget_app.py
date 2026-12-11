class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = [] #empty list

    def deposit(self, amount, description = ''):
        self.ledger.append({'amount': amount, 'description': description}) #deposits are dictionaries that will be added to self.ledger list

    def get_balance(self): 
        total = 0
        for transaction in self.ledger:
            total += transaction['amount']
        return total

    def check_funds(self, amount):
       if amount > self.get_balance():
           return False
       else:
           return True

    def withdraw(self, amount, description = ''):
        if self.check_funds(amount) == True:
            self.ledger.append({'amount': -amount, 'description': description})
            return True
        return False

    def transfer(self, amount, category):
        if self.check_funds(amount) == True:
            self.withdraw(amount, f'Transfer to {category.name}')
            category.deposit(amount, f'Transfer from {self.name}')
            return True
        return False

    def __str__(self):
        output = f"{self.name.center(30, '*')}\n"
        for item in self.ledger:
            output += f"{item['description'][:23]:<23}{item['amount']:>7.2f}\n"
        output += f"Total: {self.get_balance():.2f}"
        return output

def create_spend_chart(categories):
    spent_per_categories = []
    for category in categories:
        spent = 0
        for item in category.ledger:
            if item['amount'] < 0:
                spent += -item['amount']
        spent_per_categories.append(spent)
    
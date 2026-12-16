class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({"amount": amount, "description": description})

    def get_balance(self):
        return sum(transaction["amount"] for transaction in self.ledger)

    def check_funds(self, amount):
        return amount <= self.get_balance()

    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        return False

    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount, f"Transfer to {category.name}")
            category.deposit(amount, f"Transfer from {self.name}")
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
        spent = sum(-item["amount"] for item in category.ledger if item["amount"] < 0)
        spent_per_categories.append(spent)

    total_spent = sum(spent_per_categories)
    rounded_percentages = [
        int(round((amount / total_spent) * 100, 10)) // 10 * 10 if total_spent > 0 else 0
        for amount in spent_per_categories
    ]

    chart = "Percentage spent by category\n"
    for i in range(100, -10, -10):
        chart += f"{i:>3}| "
        for rounded_amount in rounded_percentages:
            chart += "o  " if rounded_amount >= i else "   "
        chart += "\n"

    chart += "    " + "-" * (len(categories) * 3 + 1) + "\n"

    max_len = max((len(category.name) for category in categories), default=0)
    for i in range(max_len):
        chart += "     "
        for category in categories:
            chart += (category.name[i] + "  ") if i < len(category.name) else "   "
        if i < max_len - 1:
            chart += "\n"

    return chart


if __name__ == "__main__":
    food = Category("Food")
    food.deposit(1000, "initial deposit")
    food.withdraw(10.15, "groceries")
    food.withdraw(15.89, "restaurant and more food for dessert")

    clothing = Category("Clothing")
    food.transfer(50, clothing)
    clothing.withdraw(25.55)

    auto = Category("Auto")
    auto.deposit(1000, "initial deposit")
    auto.withdraw(15, "gas")

    print(food)
    print()
    print(create_spend_chart([food, clothing, auto]))

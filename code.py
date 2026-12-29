expenses = [
    {"item": "Lunch", "category": "Food", "amount": 120},
    {"item": "Bus", "category": "Travel", "amount": 40},
    {"item": "Notebook", "category": "Study", "amount": 60},
    {"item": "Dinner", "category": "Food", "amount": 150},
]

def add_expense(expenses, item, category, amount):
    expenses.append({"item": item, "category": category, "amount": amount})


def total_expense(expenses):
    sum = 0
    for i in expenses:
        sum += i["amount"]
    return sum

def largest_expense(expenses):
    d = expenses[0]
    for expense in expenses[1:]:
        if(expense["amount"]> d["amount"]):
            d = expense
    print(d)     

def category_totals(expenses):
    ct = {}
    for expense in expenses:
        category = expense["category"]
        amt = expense["amount"]
        if category not in ct:
            ct[category] = amt
        else:
            ct[category] += amt
    return ct 


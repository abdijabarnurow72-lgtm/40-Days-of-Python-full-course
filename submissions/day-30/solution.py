import json

def add_expense(expenses,description,category,amount):
    if amount<=0: raise ValueError("Amount must be positive")
    expenses.append({"description":description,"category":category,"amount":amount})
def total_expenses(expenses): return sum(e["amount"] for e in expenses)
def category_totals(expenses):
    result={}
    for e in expenses: result[e["category"]]=result.get(e["category"],0)+e["amount"]
    return result
def save_expenses(expenses,path):
    with open(path,"w",encoding="utf-8") as f: json.dump(expenses,f)
def load_expenses(path):
    with open(path,"r",encoding="utf-8") as f: return json.load(f)

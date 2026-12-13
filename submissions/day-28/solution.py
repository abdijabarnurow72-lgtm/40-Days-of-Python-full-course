triple=lambda number:number*3
def apply_tax(prices,rate): return [round(price*(1+rate),2) for price in prices]
def passing_marks(marks): return list(filter(lambda mark:mark>=50,marks))
def sort_students(records): return sorted(records,key=lambda row:row[1],reverse=True)

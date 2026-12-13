def calculate(first,operator,second):
    if operator=="+": return first+second
    if operator=="-": return first-second
    if operator=="*": return first*second
    if operator=="/":
        if second==0: raise ZeroDivisionError("Cannot divide by zero")
        return first/second
    raise ValueError("Unsupported operator")

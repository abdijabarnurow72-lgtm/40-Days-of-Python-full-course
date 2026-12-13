def safe_divide(a,b):
    try:
        if b==0: raise ValueError("Cannot divide by zero")
        return a/b
    except TypeError as e: raise ValueError("Inputs must be numeric") from e

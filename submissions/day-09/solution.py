def multiplication_table(number):
    if number < 1: raise ValueError("Positive integer required")
    return [f"{number} x {i} = {number*i}" for i in range(1,13)]

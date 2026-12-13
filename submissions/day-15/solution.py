def calculate_discount(price,rate):
    if not 0<=rate<=1: raise ValueError("Rate must be between zero and one")
    return price*(1-rate)
def min_max(numbers):
    if not numbers: raise ValueError("Numbers cannot be empty")
    return min(numbers),max(numbers)

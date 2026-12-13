def square_numbers(n): return [x*x for x in range(1,n+1)]
def filter_multiples(numbers,divisor):
    if divisor==0: raise ValueError("Divisor cannot be zero")
    return [x for x in numbers if x%divisor==0]
def square_map(numbers): return {x:x*x for x in numbers}

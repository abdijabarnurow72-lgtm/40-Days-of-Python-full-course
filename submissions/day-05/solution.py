def calculate(a,b):
    return {"add":a+b,"subtract":a-b,"multiply":a*b,"divide":a/b,"floor_divide":a//b,"remainder":a%b,"power":a**b}
def is_eligible(age,has_id):
    return age >= 18 and has_id

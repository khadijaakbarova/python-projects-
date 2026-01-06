def add (a,b):
    return a + b
def sub (a,b):
    return a - b
def mul (a,b):
    return a * b 
def div (a,b):
    if b == 0:
        return "oshibka"
    return a / b

a = float(input("chislo"))
b = float(input("chislo"))
print(add (a,b))
print(mul (a,b))
print(sub (a,b))
print(div (a,b))

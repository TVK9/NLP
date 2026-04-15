def data_types_operators_flow():
    a = 15
    b = 4.2
    c = "Python"
    d = False

    add = a + b
    sub = a - b
    mul = a * b
    div = a / b
    mod = a % 4

    if a % 2 == 0:
        res = "Even"
    else:
        res = "Odd"

    for i in range(3):
        print(i, add, sub, mul, div, mod, res, c, d)

data_types_operators_flow()


# -----------------------

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

def hexadecimal_to_decimal(h):
    return int(h, 16)

def octal_to_decimal(o):
    return int(o, 8)

print(factorial(5))
print(hexadecimal_to_decimal("1A"))
print(octal_to_decimal("12"))
def data_types_operators_flow():
    a = 10
    b = 3.5
    c = "Hello"
    d = True

    add = a + b
    sub = a - b
    mul = a * b
    div = a / b
    mod = a % 3

    if a > 5:
        res = "Greater"
    else:
        res = "Smaller"

    for i in range(3):
        print(i, add, sub, mul, div, mod, res, c, d)

data_types_operators_flow()
# ---------------------------------

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

def binary_to_decimal(b):
    return int(b, 2)

def decimal_to_octal(n):
    return oct(n)[2:]

print(factorial(5))
print(binary_to_decimal("1010"))
print(decimal_to_octal(10))
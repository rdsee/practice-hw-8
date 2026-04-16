def range_function(a, b):
    if a == b:
        return b

    return b + range_function(a, b - 1)

a = int(input('Enter first number: '))
b = int(input('Enter second number: '))

print(range_function(a, b))
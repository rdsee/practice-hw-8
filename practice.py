# #
#
# message = lambda: print("hello world")
# message()
#

#
# def calculation(a, b, operator) -> None:
#     print(f'Result: {operator(a, b)}')
#
# calculation(3, 5, lambda a, b: a + b)

# def math_calculation(user_choice):
#     match user_choice:
#         case "+":
#             return lambda a, b: a + b
#         case "-":
#             return lambda a, b: a - b
#         case "*":
#             return lambda a, b: a * b
#         case "/":
#             return lambda a, b: a / b
#         case _:
#             raise Exception(f"Invalid input: {user_choice}")
#
# try:
#     operation = input("Enter a math operation: ")
#     math_operation = math_calculation(operation)
#     result = math_operation(4, 5)
#     print(f'Result: {result}' )
# except Exception as e:
#     print(e)

#Области видимости

# number = 10 #Global
#
# def calculate():
#     number = 11
#
#     if 1: #enclosing
#         number = 12
#
#         if 2: #local
#             number = 13
#     print(number)
#
# print(number)
# calculate()
# print(number)
# number = 35
# print(number)
# calculate()

# number = 10
#
# def outer():
#     global number
#     new_number = number
#     new_number += 1
#     print(new_number)
#
#     def inner():
#         global number
#         number = number + 3
#         nonlocal new_number
#         new_number += 3
#         print(number)
#         print(new_number)
#
#         def inner2():
#             global number
#             nonlocal new_number
#             new_number = 3
#             print(new_number)
#         inner2()
#     inner()
#
# print(number)
# outer()
# Closure

# def outer():
#     number = 10
#     print("Outer")
#     test = 1
#     test2 = 2
#
#     def inner():
#         nonlocal number
#         number += 1
#         print(number)
#
#     return inner
#
# result = outer()
# result()
# result()
# result()

#Recursion
#
# def factorial(n):
#     if n <= 1:
#         return 1
#
#     return n * factorial(n-1)
#
# print(factorial(5))
#
# # Recursion example: countdown
# def countdown(n):
#     if n <= 0:        # база: стоп
#         print("Go!")
#         return
#
#     print(n)
#     countdown(n - 1)  # вызываем себя, но n становится меньше
#
# countdown(5)


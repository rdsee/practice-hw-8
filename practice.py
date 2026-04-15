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



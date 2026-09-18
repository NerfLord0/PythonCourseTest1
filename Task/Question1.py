# 1. Sum of Two Numbers
# Write a function that takes two integers and returns their sum.

def sum_numbers(x,y):
    return x + y

try:
    num1 = int(input('Enter first number: '))
    num2 = int(input('Enter second number: '))

    sum_result = sum_numbers(num1, num2)

    print ('Sum of numbers:', sum_result)

except ValueError:
    print('Please enter integer values only')
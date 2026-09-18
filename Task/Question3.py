# Find the Largest of Three Numbers
# Write a function that takes three numbers and returns the largest.

def find_largest_num(numbers):
    # if x >= y and x >= z:
    #     return x
    # elif y >= x and y >= z:
    #     return y
    # else:
    #     return z
    largest = numbers[0]

    for num in numbers:
        if num > largest:
            largest = num

    return largest

try:
    # num1 = int(input('Enter first number: '))
    # num2 = int(input('Enter second number: '))
    # num3 = int(input('Enter third number: '))

    # largest_num = find_largest_num(num1, num2, num3)

    # print('Largest number: ', largest_num)

    count = int(input('How many numbers do you want to enter? '))

    numbers = []
    for i in range(count):
        number = int(input('Enter a number: '))
        numbers.append(number)

    if len(numbers) == 0:
        print('Please enter atleast one number')
    else:
        print('Largest number: ', find_largest_num(numbers))

except ValueError:
    print('Please enter integer values only')
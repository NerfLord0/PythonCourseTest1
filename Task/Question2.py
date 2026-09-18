# Reverse a String
# Write a function that takes a string and returns it reversed.

def reverse_string(text):
    if input_string == "":
            return 'Error: String cannot be empty'
    
    return text[::-1]

try:
    input_string = input('Enter a string: ')

    result = reverse_string(input_string)

    print(result)

except ValueError:
    print('Invalid input')

    
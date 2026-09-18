# Count Vowels in a String
# Write a function that counts the number of vowels (a, e, i, o, u — case-insensitive) in a given
# string.

def vowel_count(text):
    count = 0

    for char in text:
        if char.lower() in 'aeiou':
            count += 1

    return count

try:
    text = input('Enter a string: ')

    if text == "":
        print('Please enter a valid string')
    else:
        num_vowel = vowel_count(text)
        print('Number of vowels: ',num_vowel)

except ValueError:
    print('Invalid input')
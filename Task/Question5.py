# Count Frequency of Words
# Write a function that takes a sentence (string) and returns a dictionary with the frequency of
# each word.

def word_frequency(sentence):
    word_count = {}

    for word in sentence.lower().split():
        word_count[word] = word_count.get(word, 0) + 1

    return word_count

try:
    sentence = input('Enter a sentence: ')

    if sentence == "":
        print('Please enter a valid sentence')
    else:
        result = word_frequency(sentence)
        print(result)

except ValueError:
    print('Invalid input')
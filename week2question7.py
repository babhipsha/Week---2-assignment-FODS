#7. Write a function word_frequency(sentence) that takes a sentence as input and returns a dictionary containing the frequency of each word in the sentence. [Hint: split the sentence into words and iterate to check the word frequency.]

def word_frequency(sentence):

    words = sentence.split()

    frequency = {}

    for word in words:

        if word in frequency:
            frequency[word] += 1

        else:
            frequency[word] = 1

    return frequency


sentence = input("Enter a sentence: ")

result = word_frequency(sentence)

print("\nWord Frequency:")
print(result)
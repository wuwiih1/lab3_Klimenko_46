def count_words(sentence):
    words = 0
    for i in range(len(sentence)):
        if sentence[i] == " ":
            words += 1
    return words + 1

sentence = input()
print(count_words(sentence))
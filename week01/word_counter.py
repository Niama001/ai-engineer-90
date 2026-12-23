def count_words(text):
    counts = {}
    text = text.lower().split()
    for i in text:
        if i in counts:
            counts[i] += 1
        else:
            counts[i] = 1
    return counts


print(count_words("The cat sat on the mat the end"))
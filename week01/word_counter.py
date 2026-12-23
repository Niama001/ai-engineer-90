def count_words(text):
    counts = {}
    # TODO 1: make the text lowercase and split it into words

    text = text.lower().split()

    # TODO 2: loop over the words

    for i in text:
        if i in counts:
            counts[i] += 1
        else:
            counts[i] = 1
    # TODO 3: if the word is already in counts, add 1
    #         if not, start it at 1
    return counts


print(count_words("The cat sat on the mat the end"))
# Comprehensions: each example shows the for loop first, then the one-line version.
#
# Patterns:
#   list:    [value for item in items if condition]
#   dict:    {key: value for item in items}
#   set:     {value for item in items}
#   if/else: [a if condition else b for item in items]


# 1. LIST WITH A FILTER: keep words longer than 2 letters, in uppercase
words = ["hi", "python", "ai", "engineer"]

# for loop
result = []
for word in words:
    if len(word) > 2:
        result.append(word.upper())
print("1. loop:         ", result)

# comprehension
result = [word.upper() for word in words if len(word) > 2]
print("1. comprehension:", result)


# 2. LIST OF NUMBERS WITH A FILTER: double the numbers bigger than 2
numbers = [1, 2, 3, 4, 5]

# for loop
doubled = []
for n in numbers:
    if n > 2:
        doubled.append(n * 2)
print("2. loop:         ", doubled)

# comprehension
doubled = [n * 2 for n in numbers if n > 2]
print("2. comprehension:", doubled)


# 3. DICT: map each word to its length
animals = ["cat", "python", "ai"]

# for loop
lengths = {}
for word in animals:
    lengths[word] = len(word)
print("3. loop:         ", lengths)

# comprehension
lengths = {word: len(word) for word in animals}
print("3. comprehension:", lengths)


# 4. SET: unique first letters (a set removes duplicates)
names = ["Ana", "Ben", "Amy", "Bob"]

# for loop
first_letters = set()
for name in names:
    first_letters.add(name[0])
print("4. loop:         ", first_letters)

# comprehension
first_letters = {name[0] for name in names}
print("4. comprehension:", first_letters)


# 5. IF/ELSE: choose a value for every item (nothing is filtered out)
scores = [90, 45, 72]

# for loop
labels = []
for score in scores:
    if score >= 60:
        labels.append("pass")
    else:
        labels.append("fail")
print("5. loop:         ", labels)

# comprehension
labels = ["pass" if score >= 60 else "fail" for score in scores]
print("5. comprehension:", labels)


# WHEN IS A NORMAL LOOP CLEARER?
# My answer:
# A normal loop is usually better when:
#   there are several steps for each item
#   you're updating something as you go, like a count or a total
#   you only want to do something, like print, and not build a new list
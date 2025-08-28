from collections import Counter

def most_frequent_char(s):
    counter = Counter(s)
    char, _ = counter.most_common(1)[0]
    return char


print(most_frequent_char("hello"))     
print(most_frequent_char("sandspace"))

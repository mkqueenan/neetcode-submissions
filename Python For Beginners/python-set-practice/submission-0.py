from typing import List

def contains_duplicate(words: List[str]) -> bool:
    s_ = set()
    l_ = []
    for word in words:
        s_.add(word)
        l_.append(word)
    return not len(s_) == len(l_)

# do not modify code below this line
print(contains_duplicate(["hello", "world", "hello"]))
print(contains_duplicate(["hello", "world", "i", "am", "great"]))
print(contains_duplicate(["hello", "hello", "hello"]))
print(contains_duplicate(["Hello", "hellooo", "hello"]))

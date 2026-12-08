from typing import List


def count_unique_words(words: List[str]) -> int:
    s_ = set()
    for word in words:
        s_.add(word)
    return(len(s_))


# do not modify code below this line
print(count_unique_words(["hello", "world", "hello", "goodbye"]))
print(count_unique_words(["hello", "world", "i", "am", "world"]))
print(count_unique_words(["hello", "hello", "hello"]))
print(count_unique_words([]))

from typing import Dict # this adds type hinting for Dict

def count_characters(word: str) -> Dict[str, int]:
    d_ = {}
    for ch in word:
        if ch in d_:
            d_[ch] = d_[ch] + 1
        else:
            d_[ch] = 1
    return d_




# don't modify below this line
print(count_characters("hello"))
print(count_characters("world"))
print(count_characters("hello world"))
print(count_characters("this is a longer sentence"))

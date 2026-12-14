from typing import List, Tuple


def best_student(scores: List[Tuple[str, int]]) -> str:
    max_ = ["None", -1]
    for name, score in scores:
        max_name, max_score = max_
        if score > max_score:
            max_ = [name, score]
    return max_[0]


# do not modify below this line
print(best_student([("Alice", 90), ("Bob", 80), ("Charlie", 70)]))
print(best_student([("Alice", 90), ("Bob", 80), ("Charlie", 100)]))
print(best_student([("Alice", 90), ("Bob", 100), ("Charlie", 70)]))
print(best_student([("Alice", 90), ("Bob", 90), ("Charlie", 80), ("David", 100)]))

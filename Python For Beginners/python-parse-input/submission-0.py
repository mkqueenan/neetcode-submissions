from typing import List

def read_integers() -> List[int]:
    strs = input().split(",")
    return [int(x) for x in strs]

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())

class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        lst, onePtr, twoPtr, oneLen, twoLen = [], 0, 0, len(word1), len(word2)
        while onePtr < oneLen and twoPtr < twoLen:
            lst.append(word1[onePtr])
            lst.append(word2[twoPtr])
            onePtr += 1
            twoPtr += 1
        if onePtr == oneLen and twoPtr == twoLen:
            return "".join(lst)
        else:
            if onePtr == oneLen:
                lst.append(word2[twoPtr:])
            else:
                lst.append(word1[onePtr:])
            return "".join(lst)
            

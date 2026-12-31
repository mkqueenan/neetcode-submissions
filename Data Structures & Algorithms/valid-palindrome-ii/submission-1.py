class Solution:
    def twoPointer(self, cleanedS: str) -> Tuple[bool, dict]:
        leftIdx, rightIdx, skipped = 0, len(cleanedS) - 1, False
        while leftIdx < rightIdx:
            if cleanedS[leftIdx] == cleanedS[rightIdx]:
                leftIdx += 1
                rightIdx -= 1
            else:
                return False, {"leftIdx": leftIdx, "rightIdx": rightIdx}
        return True, {}
    def validPalindrome(self, s: str) -> bool:
        clean = "".join(ch.lower() for ch in s if ch.isalnum())
        results = self.twoPointer(clean)
        if results[0]:
            return True
        else:
            stripLeft, stripRight = results[1]["leftIdx"], results[1]["rightIdx"]
            newSFromLeft = clean[:stripLeft] + clean[stripLeft + 1:]
            newSFromRight = clean[:stripRight] + clean[stripRight + 1:]
            attemptLeft = self.twoPointer(newSFromLeft)
            if attemptLeft[0]:
                return True
            else:
                attemptRight = self.twoPointer(newSFromRight)
                if attemptRight[0]:
                    return True
                else:
                    return False

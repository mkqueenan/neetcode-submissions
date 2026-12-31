class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = "".join(ch.lower() for ch in s if ch.isalnum())
        leftIdx, rightIdx = 0, len(clean) - 1
        while leftIdx < rightIdx:
            if clean[leftIdx] == clean[rightIdx]:
                leftIdx += 1
                rightIdx -= 1
            else:
                return False
        return True
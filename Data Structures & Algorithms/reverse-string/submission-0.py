class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        leftIdx, rightIdx = 0, len(s) - 1
        while leftIdx < rightIdx:
            s[leftIdx], s[rightIdx] = s[rightIdx], s[leftIdx]
            leftIdx += 1
            rightIdx -= 1
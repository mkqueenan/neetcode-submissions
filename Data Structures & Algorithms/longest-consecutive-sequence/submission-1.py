class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s, maxLength = set(nums), 0
        for value in s:
            if value - 1 in s: continue
            else:
                length = 1
                while value + 1 in s:
                    length += 1
                    value += 1
                maxLength = max(length, maxLength)
        return maxLength
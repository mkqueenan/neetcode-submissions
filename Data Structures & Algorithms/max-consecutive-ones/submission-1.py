class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        if not nums: return 0
        else:
            max_, curr = 0, 0
            for num in nums:
                if num == 1:
                    curr += 1
                else:
                    max_ = max(max_, curr)
                    curr = 0
            return max(max_, curr)
                
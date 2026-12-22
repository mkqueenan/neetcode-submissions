class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        c = {}
        for num in nums:
            if num in c:
                c[num] += 1
            else:
                c[num] = 1
        return not all(v <= 1 for v in c.values())
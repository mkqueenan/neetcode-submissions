class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        for idx, num in enumerate(nums):
            diff = target - num
            d[diff] = (num, idx)
        for idx, num in enumerate(nums):
            if num in d.keys() and idx != d[num][1]:
                return [idx, d[num][1]]
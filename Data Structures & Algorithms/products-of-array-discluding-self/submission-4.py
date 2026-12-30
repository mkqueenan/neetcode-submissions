class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left, right, out = [], [0] * len(nums), [0] * len(nums)
        runningTotal = 1
        for num in nums:
            left.append(runningTotal)
            runningTotal *= num
        runningTotal = 1
        for i in range(len(nums) - 1, -1, -1):
            right[i] = runningTotal
            runningTotal *= nums[i]
        for i in range(0, len(nums), 1):
            out[i] = left[i] * right[i]
        return out

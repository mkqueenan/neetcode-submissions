class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        right, out = [0] * len(nums), [0] * len(nums)
        runningTotal = 1
        for idx, num in enumerate(nums):
            out[idx] = runningTotal
            runningTotal *= num
        runningTotal = 1
        for i in range(len(nums) - 1, -1, -1):
            out[i] = out[i] * runningTotal
            runningTotal *= nums[i]
        return out

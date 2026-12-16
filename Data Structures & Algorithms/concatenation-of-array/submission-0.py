class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = [0] * (len(nums) * 2)
        for idx, val in enumerate(nums):
            ans[idx] = val
        for idx, val in enumerate(nums):
            ans[idx + len(nums)] = val
        return ans
        
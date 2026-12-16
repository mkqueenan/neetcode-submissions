class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        count, k = 0, 0
        for idx, num in enumerate(nums):
            if num == val:
                continue
            else:
                count += 1
                nums[k], nums[idx] = nums[idx], nums[k]
                k += 1
        return count
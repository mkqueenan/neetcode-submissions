class Solution:
    def customSort(self, val: int) -> tuple[int, int]:
        if val == -1:
            return (1, val)
        else:
            return(0, val)
    def removeElement(self, nums: List[int], val: int) -> int:
        if not nums: return 0
        else:
            count = 0
            for idx, num in enumerate(nums):
                if num == val:
                    nums[idx] = -1
                else:
                    count += 1
            nums.sort(key=self.customSort)
            return count

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if len(nums) < 3: return []
        else:
            s = set()
            nums = sorted(nums)
            holding, leftIdx, rightIdx = 0, 1, len(nums) - 1
            while holding < len(nums) - 2:
                currTarget = -nums[holding]
                while leftIdx < rightIdx:
                    currSum = nums[leftIdx] + nums[rightIdx]
                    if currSum == currTarget:
                        s.add((nums[holding], nums[leftIdx], nums[rightIdx]))
                        leftIdx += 1
                    else:
                        if currSum < currTarget:
                            leftIdx += 1
                        else:
                            rightIdx -= 1
                holding += 1
                leftIdx = holding + 1
                rightIdx = len(nums) - 1
            return [x for x in s]

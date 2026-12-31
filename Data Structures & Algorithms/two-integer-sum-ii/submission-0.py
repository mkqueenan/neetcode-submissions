class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        leftIdx, rightIdx = 0, len(numbers) - 1
        while leftIdx < rightIdx:
            currentTotal = numbers[leftIdx] + numbers[rightIdx]
            if currentTotal == target: return [leftIdx + 1, rightIdx + 1]
            if currentTotal < target:
                leftIdx += 1
            else:
                rightIdx -= 1
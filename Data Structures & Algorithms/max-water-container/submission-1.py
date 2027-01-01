class Solution:
    def calculateArea(self, leftHeight: int, rightHeight: int, distance: int) -> int:
        return distance * min(leftHeight, rightHeight)

    def maxArea(self, heights: List[int]) -> int:
        maxValue, leftPtr, rightPtr = 0, 0, len(heights) - 1
        while leftPtr < rightPtr:
            maxValue = max(self.calculateArea(heights[leftPtr], heights[rightPtr], abs(leftPtr - rightPtr)), maxValue)
            if heights[leftPtr] < heights[rightPtr]:
                leftPtr += 1
            else:
                rightPtr -= 1
        return maxValue
class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for idx in range(0, len(arr) - 1):
            currMax = arr[idx + 1]
            for kdx in range(idx + 1, len(arr)):
                currMax = max(currMax, arr[kdx])
            arr[idx] = currMax
        arr[-1] = -1
        return arr
from collections import defaultdict
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        groups = defaultdict(int)
        for num in nums:
            groups[num] += 1
        h = []
        for value, frequency in groups.items():
            heapq.heappush(h, (-frequency, value))
        l = []
        for i in range(k):
            l.append(heapq.heappop(h)[1])
        return l
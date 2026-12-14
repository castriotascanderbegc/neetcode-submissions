import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        self.maxHeap = [-1 * n for n in stones]
        heapq.heapify(self.maxHeap)

        while len(self.maxHeap) > 1:

            x = heapq.heappop(self.maxHeap)
            y = heapq.heappop(self.maxHeap)

            if x < y:
                heapq.heappush(self.maxHeap, x - y)
        
        return abs(self.maxHeap[0]) if len(self.maxHeap) else 0

        
import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):

        self.heap = [-1 * n for n in nums]
        heapq.heapify(self.heap)
        self.k = k

    def add(self, val: int) -> int:

        heapq.heappush(self.heap, (val * -1))

        elems = []

        for i in range(self.k):
            elems.append(heapq.heappop(self.heap))

        toReturn = elems[self.k - 1]

        for i in range(len(elems)):
            heapq.heappush(self.heap, elems.pop())

        return toReturn * -1

        

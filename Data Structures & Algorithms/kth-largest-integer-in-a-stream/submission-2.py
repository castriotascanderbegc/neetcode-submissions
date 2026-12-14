import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        # create a minHeap with the K largest values
        self.minHeap, self.k = nums, k
        heapq.heapify(self.minHeap)
        # need to remove len(minHeap) - k smallest values in the minHeap to only have the K largest values
        # until length of the minHeap is greater than k
        while len(self.minHeap) > self.k:
            # pop the minimum value
            heapq.heappop(self.minHeap)

        # at this point our minHeap only contains the K largest values

    def add(self, val: int) -> int:
        # push the value in the minHeap 
        heapq.heappush(self.minHeap, val)
        # if we now have more than K elements in the heap
        if len(self.minHeap) > self.k:
            # pop from the heap to keep the K largest elems
            heapq.heappop(self.minHeap)
        
        # the smallest element will be at index 0, at the root of the minHeap of the K largest values
        return self.minHeap[0]

        

"""
    The median is the middle value in a sorted list of integers. 
    For lists of even length, there is no middle value, so the median is the mean of the two middle values.

    For example:

    For arr = [1,2,3], the median is 2.
    For arr = [1,2], the median is (1 + 2) / 2 = 1.5
    
    Implement the MedianFinder class:

    MedianFinder() initializes the MedianFinder object.
    void addNum(int num) adds the integer num from the data stream to the data structure.
    double findMedian() returns the median of all elements so far.

"""

import heapq

class MedianFinder:
    """
        Using a two heaps approach allows us to find the median in constant time and insert an element in logn

        max_heap: will store smaller half of the values. Top of max_heap will be the the largest value in the smaller half
        min_heap: will store greater half of the values. Top of min_heap will be the smallest value in the greater half

        The median can be find by taking the max from the min_heap and the min from the max_heap

        At any given iteration, the sizes of both heaps should only differ by at most 1 element.

        Even number of elements
            The median is found by averaging the max from min_heap and min from max_heap
        Odd number of elements
            The median is found in whichever heap has an extra element
    """

    def __init__(self):
        self.small, self.large = [], []
    
    # insertion can be performed in O(log n)
    def addNum(self, num: int) -> None:
        """
            1. Insert the new element into the max-heap.
            2. If the max from the max-heap is larger than the min-heap, we will shift it to the min-heap.
            3. If the size of the two heaps differ by more than 1, we will transfer elements between the two heaps to ensure the size property.
        """
        # Push to the max heap and swap with min heap if needed.
        heapq.heappush(self.small, -1 * num)
        
        # swap with min heap if needed
        if (self.small and self.large and (-1 * self.small[0]) > self.large[0]):
            val = -1 * heapq.heappop(self.small)
            heapq.heappush(self.large, val)
        
        # handle uneven size
        if len(self.small) > len(self.large) + 1:
            val = -1 * heapq.heappop(self.small)
            heapq.heappush(self.large, val)
        if len(self.large) > len(self.small) + 1:
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, val * -1)

    def findMedian(self) -> float:
        # odd lenghts  
        if len(self.small) > len(self.large):
            return -1 * self.small[0]
        elif len(self.large) > len(self.small):
            return self.large[0]
        
        # even lenght
        return (-1 * self.small[0] + self.large[0]) / 2
        

        
        
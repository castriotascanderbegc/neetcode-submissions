class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # let's first sort the input array intervals
        intervals.sort(key=lambda pair: pair[0])

        # initialize our result
        res = 0

        # have a pointer to last visited end
        lastEnd = intervals[0][1]

        # iterate through the intervals array
        for start, end in intervals[1: ]:
            if start >= lastEnd:
                lastEnd = end
            else:
                res += 1
                lastEnd = min(lastEnd, end)
        return res

        
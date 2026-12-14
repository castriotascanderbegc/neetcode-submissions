class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        res = []
        intervals.sort()
        for i in range(len(intervals)):
            if not res:
                res.append(intervals[i])
            else:
                # if overlap with last appended/merged interval
                if res[-1][1] >= intervals[i][0]:
                    # merge
                    start = min(res[-1][0], intervals[i][0])
                    end = max(res[-1][1], intervals[i][1])
                    res[-1] = [start, end]
                else:
                    res.append(intervals[i])         
        return res
"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # sort the input array of intervals based on the start time
        intervals.sort(key = lambda i: i.start)

        # loop through the intervals and 
        # compare intervals[i].end with intervals[i + 1].start to check if they overal
        for i in range(1, len(intervals)):
            if intervals[i].start < intervals[i - 1].end:
                return False
            
        return True
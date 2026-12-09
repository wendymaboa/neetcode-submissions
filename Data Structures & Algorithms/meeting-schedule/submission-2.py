"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # i just need ti detect overlapping intervals

        intervals.sort(key=lambda i:i.start)

        if not intervals:
            return True

        res=[intervals[0]]

        for i in range(1,len(intervals)):
            LastEnd=res[-1].end
            if intervals[i].start < LastEnd :
                return False
            else:
                res.append((intervals[i]))
        
        return True


"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # minimum number of days required to schedule all meeting without any conflict
        # it's like nonoverlapping all over again.

        # if not intervals:
        #     return 0
        
        # days=1
        # intervals.sort(key=lambda i:i.start)
        # res=[intervals[0]]

        # for i in range(1,len(intervals)):
        #     lastEnd=res[-1].end
        #     if intervals[i].start < lastEnd:
        #         # if there's an overlap then we'll have to move to the next day
        #         days += 1
        #     res.append(intervals[i])
        
        # return days

        start = sorted([i.start for i in intervals])
        end = sorted([i.end for i in intervals])

        s , e = 0, 0
        res, count= 0, 0

        while s<len(intervals):
            if start[s] < end[e]:
                # it means a meeting just started
                s += 1
                count += 1
            else:
                # means a meeting just ended
                e += 1
                count -= 1
            res=max(res, count)
        
        return res
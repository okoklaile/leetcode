
from typing import List
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x:x[0])
        n=len(intervals)
        res=[intervals[0]]
        for i in range(1,n):
            if intervals[i][0]<=res[-1][1]:
                
                end = max(intervals[i][1],res[-1][1])
                res[-1][1]=end
            else:
                res.append(intervals[i])
        print(res)
        return res
#先初始化res为intervals[0]。比较要用res的末尾list和当前list比较，
#符合就先改变res末尾list的end，不符合时才重新append，改变队尾list


intervals = [[1,3],[2,6],[8,10],[15,18]]
Solution().merge(intervals)
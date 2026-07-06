class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: (x[0], -x[1]))
        size = len(intervals)
        max_end = intervals[0][1]
        for i in range(1, len(intervals)):
            if intervals[i][1] <= max_end:
                size -= 1
            else:
                max_end = intervals[i][1]
        return size
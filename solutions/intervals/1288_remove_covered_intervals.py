from typing import List


class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        """
        Time:  O(n log n) - sorting dominates; the scan itself is O(n).
        Space: O(1) extra besides the in-place sort.
        Edge cases: same start ([1, 2], [1, 4]) -> -end puts the covering one first;
                    equal endpoints count as covered (inclusive >= and <=);
                    partial overlaps ([1, 4], [3, 6]) are NOT covered.
        """
        intervals.sort(key=lambda x: (x[0], -x[1]))

        out = 0
        prevStart = intervals[0][0]
        prevEnd = intervals[0][1]
        for start, end in intervals[1:]:
            if start >= prevStart and end <= prevEnd:
                out += 1
            else:
                prevStart = start
                prevEnd = end

        return len(intervals) - out

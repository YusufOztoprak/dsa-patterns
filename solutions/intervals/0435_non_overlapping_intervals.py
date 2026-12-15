from typing import List


class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        """
        Time:  O(n log n) - sorting dominates; the greedy pass itself is O(n).
        Space: O(1) extra besides the in-place sort.
        Edge cases: touching endpoints ([1, 2], [2, 3]) do NOT overlap here;
                    duplicates ([1, 2] x3) -> keep one, remove the rest;
                    a contained interval -> keep the inner one (it ends earlier).
        """
        intervals.sort()

        res = 0
        prevEnd = intervals[0][1]
        for start, end in intervals[1:]:
            if start >= prevEnd:
                prevEnd = end
            else:
                res += 1
                prevEnd = min(end, prevEnd)

        return res

from typing import List


class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        """
        Time:  O(n log n) - sorting dominates; the greedy pass itself is O(n).
        Space: O(1) extra besides the in-place sort.
        Edge cases: touching endpoints ([1, 2], [2, 3]) share one arrow;
                    a nested balloon shrinks the window ([1, 10], [2, 3] -> window ends at 3);
                    a single balloon -> 1 arrow.
        """
        points.sort()

        arrows = 1
        prevEnd = points[0][1]
        for start, end in points[1:]:
            if start > prevEnd:
                arrows += 1
                prevEnd = end
            else:
                prevEnd = min(end, prevEnd)

        return arrows

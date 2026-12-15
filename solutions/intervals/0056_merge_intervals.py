from typing import List


class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        """
        Time:  O(n log n) - sorting dominates; the merge pass itself is O(n).
        Space: O(n) for the output list.
        Edge cases: touching endpoints ([1, 4], [4, 5]) merge into [1, 5];
                    a contained interval ([1, 10], [2, 3]) keeps prev.end via max().
        """
        intervals.sort(key=lambda x: x[0])
        merged = [intervals[0]]

        for start, end in intervals[1:]:
            if start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])

        return merged

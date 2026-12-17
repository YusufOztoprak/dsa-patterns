import pytest


@pytest.mark.parametrize(
    "intervals, expected",
    [
        # LeetCode examples
        ([[1, 4], [3, 6], [2, 8]], 2),
        ([[1, 4], [2, 3]], 1),
        # Edge cases (from "Mistakes I Made")
        ([[1, 2], [1, 4]], 1),  # same start: plain sort() would put [1, 2] first
        ([[1, 4], [2, 3], [3, 4]], 1),  # reference must stay [1, 4], not move to [2, 3]
        ([[3, 10], [4, 10], [5, 11]], 2),  # equal end counts as covered (<=)
        # Other cases
        ([[1, 2]], 1),  # single interval
        ([[1, 2], [3, 4]], 2),  # no overlap
        ([[1, 4], [2, 5], [3, 6]], 3),  # partial overlaps are not covered
    ],
)
def test_remove_covered_intervals(load_solution, intervals, expected):
    solution = load_solution("intervals/1288_remove_covered_intervals.py")
    assert solution.removeCoveredIntervals(intervals) == expected

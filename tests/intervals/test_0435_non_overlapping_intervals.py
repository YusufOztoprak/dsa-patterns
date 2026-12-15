import pytest


@pytest.mark.parametrize(
    "intervals, expected",
    [
        # LeetCode examples
        ([[1, 2], [2, 3], [3, 4], [1, 3]], 1),
        ([[1, 2], [1, 2], [1, 2]], 2),
        ([[1, 2], [2, 3]], 0),  # touching endpoints do NOT overlap (unlike 56 & 57)
        # Edge cases
        ([[1, 2]], 0),  # single interval
        ([[1, 10], [2, 3], [4, 5]], 1),  # keep the earlier-ending intervals, drop [1, 10]
        ([[1, 100], [11, 22], [1, 11], [2, 12]], 2),  # greedy must track the smaller end
    ],
)
def test_erase_overlap_intervals(load_solution, intervals, expected):
    solution = load_solution("intervals/0435_non_overlapping_intervals.py")
    assert solution.eraseOverlapIntervals(intervals) == expected

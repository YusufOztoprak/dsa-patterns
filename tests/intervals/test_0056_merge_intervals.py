import pytest


@pytest.mark.parametrize(
    "intervals, expected",
    [
        # LeetCode examples
        ([[1, 3], [2, 6], [8, 10], [15, 18]], [[1, 6], [8, 10], [15, 18]]),
        ([[1, 4], [4, 5]], [[1, 5]]),  # touching endpoints merge
        ([[4, 7], [1, 4]], [[1, 7]]),  # input is not sorted
        # Edge cases
        ([[1, 2]], [[1, 2]]),  # single interval
        ([[1, 10], [2, 3]], [[1, 10]]),  # contained interval: max() keeps prev.end
        ([[1, 2], [3, 4]], [[1, 2], [3, 4]]),  # no overlap
    ],
)
def test_merge(load_solution, intervals, expected):
    solution = load_solution("intervals/0056_merge_intervals.py")
    assert solution.merge(intervals) == expected

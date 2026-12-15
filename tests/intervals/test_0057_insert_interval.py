import pytest


@pytest.mark.parametrize(
    "intervals, new_interval, expected",
    [
        # LeetCode examples
        ([[1, 3], [6, 9]], [2, 5], [[1, 5], [6, 9]]),
        ([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8], [[1, 2], [3, 10], [12, 16]]),
        # Edge cases (from "Mistakes I Made")
        ([], [5, 7], [[5, 7]]),  # intervals can be empty
        ([[1, 4]], [3, 5], [[1, 5]]),  # partial left overlap
        ([[3, 5]], [5, 7], [[3, 7]]),  # touching endpoints count as overlap
        # Position edge cases
        ([[3, 5]], [1, 2], [[1, 2], [3, 5]]),  # before all intervals
        ([[1, 2]], [3, 4], [[1, 2], [3, 4]]),  # after all intervals
        ([[1, 5]], [2, 3], [[1, 5]]),  # contained in an existing interval
        ([[2, 3], [5, 6]], [1, 7], [[1, 7]]),  # swallows every interval
    ],
)
def test_insert(load_solution, intervals, new_interval, expected):
    solution = load_solution("intervals/0057_insert_interval.py")
    assert solution.insert(intervals, new_interval) == expected

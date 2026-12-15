import pytest


@pytest.mark.parametrize(
    "points, expected",
    [
        # LeetCode examples
        ([[10, 16], [2, 8], [1, 6], [7, 12]], 2),
        ([[1, 2], [3, 4], [5, 6], [7, 8]], 4),
        ([[1, 2], [2, 3], [3, 4], [4, 5]], 2),  # touching endpoints share one arrow
        # Edge cases
        ([[1, 2]], 1),  # single balloon
        ([[1, 10], [2, 3], [4, 5]], 2),  # nested balloon must shrink the window (min)
        ([[-2147483648, 2147483647]], 1),  # 32-bit extremes
    ],
)
def test_find_min_arrow_shots(load_solution, points, expected):
    solution = load_solution("intervals/0452_minimum_number_of_arrows_to_burst_balloons.py")
    assert solution.findMinArrowShots(points) == expected

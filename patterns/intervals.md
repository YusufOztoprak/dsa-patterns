# Intervals

## When to Use
- Input consists of `[start, end]` pairs (ranges, schedules, bookings, meeting rooms).
- Keywords: *merge overlapping*, *non-overlapping*, *insert interval*, *minimum rooms/resources*.
- Usually requires sorting by `start` time (`O(n log n)`) — or by `end` time for greedy interval scheduling problems.

## Template
```python
def merge(intervals: list[list[int]]) -> list[list[int]]:
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]

    for start, end in intervals[1:]:
        if start <= merged[-1][1]:  # Overlap exists (including touching endpoints)
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])

    return merged
```

## Problems
| Problem | Difficulty | Solved Alone? | Key Insight |
|---------|------------|---------------|-------------|
| [56. Merge Intervals](https://leetcode.com/problems/merge-intervals/) | Medium | No | Sort intervals by start time, then merge in one pass whenever `current.start <= prev.end` by updating `prev.end = max(prev.end, current.end)`. |

## Mistakes I Made

### 56. Merge Intervals
- Confused `O(n log n)` sorting complexity with `O(n)` or `O(log n)` during time complexity analysis.
- Thought we needed to compare two start values after sorting — once sorted by start, `prev.start <= current.start` is already guaranteed; we only compare `current.start <= prev.end` and take `max(prev.end, current.end)`.

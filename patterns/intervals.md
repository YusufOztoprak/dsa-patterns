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
| [57. Insert Interval](https://leetcode.com/problems/insert-interval/) | Medium | No (Watched Solution) | Leverage the pre-sorted order for a single `O(n)` pass: append left non-overlapping intervals directly, expand `newInterval` like a snowball during overlaps (`min` start, `max` end), and insert `newInterval` + remaining slice as soon as the first right-side interval is reached. |

## Dry Runs

### 56. Merge Intervals
```
input (sorted): [1,3] [2,6] [8,10] [15,18]
-------------------------------------------------
start           merged = [[1,3]]
[2,6]   2 <= 3  overlap -> end = max(3,6)   merged = [[1,6]]
[8,10]  8 > 6   new block                   merged = [[1,6],[8,10]]
[15,18] 15 > 10 new block                   merged = [[1,6],[8,10],[15,18]]
```

### 57. Insert Interval
```
intervals: [1,2] [3,5] [6,7] [8,10] [12,16]    newInterval: [4,8]
-----------------------------------------------------------------
[1,2]    2 < 4    left side   -> append       res = [[1,2]]
[3,5]    overlap  -> snowball                 new = [3,8]
[6,7]    overlap  -> snowball                 new = [3,8]
[8,10]   overlap (8 is not < 8, touching)     new = [3,10]
[12,16]  10 < 12  right side  -> return res + [new] + rest
                                              = [[1,2],[3,10],[12,16]]
```

## Mistakes I Made

### 56. Merge Intervals
- Confused `O(n log n)` sorting complexity with `O(n)` or `O(log n)` during time complexity analysis.
- Thought we needed to compare two start values after sorting — once sorted by start, `prev.start <= current.start` is already guaranteed; we only compare `current.start <= prev.end` and take `max(prev.end, current.end)`.

- **57. Insert Interval:**
  - Misread `0 <= intervals.length` constraint initially as non-empty; `intervals` can be empty (`[]`), in which case `[newInterval]` must be returned.
  - Tried checking overlap directly with `start <= newStart <= end`, which misses partial left overlaps (`[1, 4]` vs `[3, 5]`) and touching endpoints; checking non-overlapping conditions (`end < newStart` and `newEnd < start`) cleanly catches all overlap cases in the `else` branch.
  - Attempted to append merged intervals inside the overlap branch before checking subsequent intervals, instead of accumulating `newInterval` until a strictly greater interval is encountered.

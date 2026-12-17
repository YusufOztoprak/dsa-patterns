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

### Variant: Greedy Interval Scheduling
Use for *minimum removals* / *maximum non-overlapping intervals*. On overlap, keep the interval that ends earlier and drop the other.
```python
def erase_overlap_intervals(intervals: list[list[int]]) -> int:
    intervals.sort()
    removed, prev_end = 0, intervals[0][1]

    for start, end in intervals[1:]:
        if start >= prev_end:  # Touching endpoints do NOT overlap here
            prev_end = end
        else:  # Overlap: drop the one that ends later
            removed += 1
            prev_end = min(prev_end, end)

    return removed
```

## Problems
| Problem | Difficulty | Solved Alone? | Key Insight |
|---------|------------|---------------|-------------|
| [56. Merge Intervals](https://leetcode.com/problems/merge-intervals/) | Medium | No | Sort intervals by start time, then merge in one pass whenever `current.start <= prev.end` by updating `prev.end = max(prev.end, current.end)`. |
| [57. Insert Interval](https://leetcode.com/problems/insert-interval/) | Medium | No (Watched Solution) | Leverage the pre-sorted order for a single `O(n)` pass: append left non-overlapping intervals directly, expand `newInterval` like a snowball during overlaps (`min` start, `max` end), and insert `newInterval` + remaining slice as soon as the first right-side interval is reached. |
| [435. Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) | Medium | No (Watched Solution) | Greedy approach: sort by start time; if `start >= prevEnd` (touching endpoints do not overlap here), update `prevEnd = end`. On overlap, increment removal count and greedily keep the interval that ends earlier (`prevEnd = min(end, prevEnd)`) to minimize future conflicts. |
| [452. Minimum Number of Arrows to Burst Balloons](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/) | Medium | Yes | Dual of 435: sort by start coordinate and start with 1 arrow. Touching endpoints (`start <= prevEnd`) can be burst by the same arrow, so shrink the valid shooting window via `prevEnd = min(end, prevEnd)` on overlap; increment `arrows` only when `start > prevEnd`. |
| [1288. Remove Covered Intervals](https://leetcode.com/problems/remove-covered-intervals/) | Medium | Yes (Guided) | Sort by `start` ascending and `end` descending (`key=lambda x: (x[0], -x[1])`) so larger intervals come first on ties. Track the last non-covered interval; if `start >= prevStart and end <= prevEnd`, increment removed count, otherwise update reference interval. Return `len(intervals) - out`. |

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

### 435. Non-overlapping Intervals
```
input (sorted): [1,2] [1,3] [2,3] [3,4]
-----------------------------------------------------------------
start                                        prevEnd = 2, res = 0
[1,3]   1 < 2   overlap -> remove one        prevEnd = min(3,2) = 2, res = 1
[2,3]   2 >= 2  touching = no overlap        prevEnd = 3
[3,4]   3 >= 3  touching = no overlap        prevEnd = 4
                                             answer = 1
```

### 452. Minimum Number of Arrows to Burst Balloons
```
input (sorted): [1,6] [2,8] [7,12] [10,16]
-----------------------------------------------------------------
start                                        prevEnd = 6, arrows = 1
[2,8]    2 <= 6   same arrow -> shrink       prevEnd = min(8,6) = 6
[7,12]   7 > 6    new arrow                  prevEnd = 12, arrows = 2
[10,16]  10 <= 12 same arrow -> shrink       prevEnd = min(16,12) = 12
                                             answer = 2
```

### 1288. Remove Covered Intervals
```
input (sorted by start asc, end desc): [1,4] [1,2] [3,4] [3,6]
-----------------------------------------------------------------
start                                        ref = [1,4], out = 0
[1,2]   1 >= 1 and 2 <= 4  covered           out = 1
[3,4]   3 >= 1 and 4 <= 4  covered           out = 2
[3,6]   6 > 4  not covered -> new reference  ref = [3,6]
                                             answer = 4 - 2 = 2
```

## Mistakes I Made

### 56. Merge Intervals
- Confused `O(n log n)` sorting complexity with `O(n)` or `O(log n)` during time complexity analysis.
- Thought we needed to compare two start values after sorting — once sorted by start, `prev.start <= current.start` is already guaranteed; we only compare `current.start <= prev.end` and take `max(prev.end, current.end)`.

- **57. Insert Interval:**
  - Misread `0 <= intervals.length` constraint initially as non-empty; `intervals` can be empty (`[]`), in which case `[newInterval]` must be returned.
  - Tried checking overlap directly with `start <= newStart <= end`, which misses partial left overlaps (`[1, 4]` vs `[3, 5]`) and touching endpoints; checking non-overlapping conditions (`end < newStart` and `newEnd < start`) cleanly catches all overlap cases in the `else` branch.
  - Attempted to append merged intervals inside the overlap branch before checking subsequent intervals, instead of accumulating `newInterval` until a strictly greater interval is encountered.

- **435. Non-overlapping Intervals:**
  - Reported time complexity as `O(n)` instead of `O(n log n)` — forgot that `intervals.sort()` dominates the single `O(n)` pass.
  - Note on endpoint rule: Unlike 56 & 57 where `[1, 4]` and `[4, 5]` merge, in 435 touching endpoints (`start == prevEnd`) are explicitly considered non-overlapping.

- **452. Minimum Number of Arrows to Burst Balloons:**
  - Initially iterated over the full `points` list instead of `points[1:]` after initializing `prevEnd = points[0][1]`; harmless here because `start <= prevEnd` was a no-op on the first element, but slicing `points[1:]` keeps loop invariants clean.

- **1288. Remove Covered Intervals:**
  - Used standard `intervals.sort()` initially, which fails tie-breaking when two intervals share the same `start` (e.g., `[[1, 2], [1, 4]]`). Using `key=lambda x: (x[0], -x[1])` ensures the covering interval appears first.
  - Initially checked `start < prevStart and end < prevEnd` instead of `start >= prevStart and end <= prevEnd` (missed ascending order direction and inclusive equality `<=`).
  - Unconditionally updated `prevStart`/`prevEnd` (or used `min`/`max` merging), which either lost the covering interval or created an imaginary merged interval. Only update inside the `else` branch.
  - Returned the removed count instead of `len(intervals) - out`.

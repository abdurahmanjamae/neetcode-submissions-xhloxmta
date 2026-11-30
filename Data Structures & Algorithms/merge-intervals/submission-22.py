class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        # The lambda returns each interval's start. For [6, 8], it returns 6.
        # Sorting by start lets me compare each interval with just the last merged one.
        intervals.sort(key=lambda interval: interval[0])
        merged = []

        for start, end in intervals:
            # If the result is empty or there's a gap, I add the current interval.
            if not merged or start > merged[-1][1]:
                merged.append([start, end])
            # Otherwise, the intervals overlap, so I keep the larger end.
            else:
                merged[-1][1] = max(merged[-1][1], end)

        return merged

# Runtime: O(n log n) — Sorting takes O(n log n), and the scan takes O(n).
# Space: O(n) — The result and Python's sort can each use O(n) space.
# Mental cue: Sort by start → gap means append → overlap means keep the larger end.
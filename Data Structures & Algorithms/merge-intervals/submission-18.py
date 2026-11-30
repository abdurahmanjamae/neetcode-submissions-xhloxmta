class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        # The lambda gives sort() the start of each interval. For [6, 8], it returns 6.
        # Sorting by start lets me check for overlap using only the last merged interval.
        intervals.sort(key=lambda interval: interval[0])
        merged = []

        for start, end in intervals:
            if not merged or start > merged[-1][1]:
                # This is the first interval, or there's a gap, so I add it.
                merged.append([start, end])
            else:
                # The intervals overlap, so I keep the larger end.
                merged[-1][1] = max(merged[-1][1], end)

        return merged

# Runtime: O(n log n) — Sorting takes O(n log n), and the scan takes O(n).
# Space: O(n) — The result and Python's sort can each use O(n) space.
# Mental cue: Sort by start → gap means append → overlap means keep the larger end.
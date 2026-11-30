class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        result = []
        new_start, new_end = newInterval

        for i, (start, end) in enumerate(intervals):
            if end < new_start:
                # This interval ends before mine starts, so I copy it.
                result.append([start, end])

            elif start > new_end:
                # This interval starts after mine ends, so I add mine first.
                result.append([new_start, new_end])
                result.extend(intervals[i:])  # Then I copy this interval and the rest.
                return result

            else:
                # They overlap, so I keep the earliest start and latest end.
                new_start = min(new_start, start)
                new_end = max(new_end, end)

        # I reached the end, so I add my interval last.
        result.append([new_start, new_end])
        return result

# Runtime: O(n) — I go through the sorted intervals once.
# Space: O(n) — The result and the slice can each take O(n) space.
# Mental cue: Copy what comes before mine → merge overlaps → add mine and the rest.
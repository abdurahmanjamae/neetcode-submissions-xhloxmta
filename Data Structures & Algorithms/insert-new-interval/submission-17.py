class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        result = []
        new_start, new_end = newInterval

        for i, (start, end) in enumerate(intervals):
            if end < new_start:
                # The existing interval ends before the new one starts, so I copy it.
                result.append([start, end])

            elif start > new_end:
                # The existing interval starts after the new one ends, so I add the new one first.
                result.append([new_start, new_end])
                result.extend(intervals[i:])  # Then I copy the current interval and the rest.
                return result

            else:
                # The intervals overlap, so I keep the earliest start and latest end.
                new_start = min(new_start, start)
                new_end = max(new_end, end)

        # I reached the end of the list, so I add the new interval last.
        result.append([new_start, new_end])
        return result

# Runtime: O(n) — One pass through the sorted intervals.
# Space: O(n) — The result and the temporary slice can each use O(n) space.
# Mental cue: Copy earlier intervals → merge overlaps → add the new interval and the rest.
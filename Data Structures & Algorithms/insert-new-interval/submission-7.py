class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        result = []
        new_start, new_end = newInterval

        for i, (start, end) in enumerate(intervals):
            if end < new_start:
                # This interval comes before the new one.
                result.append([start, end])

            elif start > new_end:
                # The new interval belongs here, before this one.
                result.append([new_start, new_end])
                result.extend(intervals[i:])
                return result

            else:
                # They overlap. Expand the new interval and keep scanning.
                new_start = min(new_start, start)
                new_end = max(new_end, end)

        result.append([new_start, new_end])
        return result

# Runtime: O(n) — One pass through the sorted intervals.
# Space: O(n) — The result and the temporary slice intervals[i:] each take up to O(n) space.
# Mental cue: Copy earlier intervals → merge overlaps → append the merged interval and the rest.
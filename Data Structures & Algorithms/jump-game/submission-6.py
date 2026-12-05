# Approach: Greedy — track the farthest index I can reach.

class Solution:
    def canJump(self, nums: list[int]) -> bool:
        # Step 1: I start at index 0.
        farthest = 0

        for i, jump in enumerate(nums):
            # Step 2: If this index is beyond my reach, I can't get to the end.
            if i > farthest:
                return False

            # Step 3: From index i, I can reach i + jump. Keep the farther reach.
            farthest = max(farthest, i + jump)

            # Step 4: If the last index is within reach, I'm done.
            if farthest >= len(nums) - 1:
                return True

        return False

# Runtime: O(n) — I check each index at most once.
# Space: O(1) — I only track a few variables.
# Mental cue: Can I reach this index? If yes, can it extend my reach?
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = []
        path = []

        def dfs(index):
            # Step 1: If I've decided on every number, save this subset and end this branch.
            if index == len(nums):
                result.append(path.copy())
                return

            # Step 2: Include the current number, then explore the next number.
            path.append(nums[index])
            dfs(index + 1)

            # Step 3: Remove the current number, then explore the choice that skips it.
            path.pop()
            dfs(index + 1)

        dfs(0)         # Start at the first number.
        return result  # Return all the saved subsets.

# Runtime: O(n * 2^n) — There are 2^n subsets, each taking up to O(n) to copy.
# Space: O(n) for the path and recursion stack, plus O(n * 2^n) for the output.
# Mental cue: Done? Save and return. Otherwise, include and explore → undo and explore.
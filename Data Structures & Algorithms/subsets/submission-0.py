class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = []
        path = []

        def dfs(index):
            # Once I've decided on every number, I save a copy of this subset.
            if index == len(nums):
                result.append(path.copy())
                return

            # I include the current number and explore the remaining choices.
            path.append(nums[index])
            dfs(index + 1)

            # I undo that choice and explore skipping the same number.
            path.pop()
            dfs(index + 1)

        dfs(0)
        return result

# Runtime: O(n * 2^n) — There are 2^n subsets, each taking up to O(n) to copy.
# Space: O(n) for the path and recursion stack, plus O(n * 2^n) for the output.
# Mental cue: Include and explore → undo and explore → save a copy at the end of each branch.
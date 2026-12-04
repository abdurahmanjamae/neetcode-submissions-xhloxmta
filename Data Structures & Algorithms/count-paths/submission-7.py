# DP Type: Bottom-up 2-D dynamic programming (tabulation)

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # Step 1: Create m rows and n columns, starting every cell at 1.
        # Base cases: The top row and first column each have one path to every cell.
        dp = [[1] * n for _ in range(m)]

        # Step 2: Start at index 1 because row 0 and column 0 are already correct.
        for row in range(1, m):
            for col in range(1, n):
                # I can reach this cell from above or from the left, so I add both counts.
                dp[row][col] = dp[row - 1][col] + dp[row][col - 1]

        # Step 3: Return the path count in the bottom-right cell.
        return dp[m - 1][n - 1]

# Runtime: O(m * n) — I create the grid and calculate each interior cell once.
# Space: O(m * n) — The table stores one count per cell.
# Mental cue: Top row and first column are 1 → add above + left → return bottom-right.
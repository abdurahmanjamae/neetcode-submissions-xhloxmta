# DP Type: Top-Down Dynamic Programming (Memoization)

class Solution:
    def climbStairs(self, n: int) -> int:
        # Step 1: Initialize base cases
        memo = {1: 1, 2: 2}

        def dp(n):
            # Step 2: Return cached result if available
            if n in memo:
                return memo[n]

            # Step 3: Calculate and cache the result
            memo[n] = dp(n - 1) + dp(n - 2)
            return memo[n]

        return dp(n)

# Time Complexity: O(n) — Each subproblem is computed only once due to memoization.

# Space Complexity: O(n) — The memo dictionary and recursion stack each require O(n) space.
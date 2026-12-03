# DP Type: Bottom-up 1-D dynamic programming (tabulation)

class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)

        # Step 1: Base case — if there's only one house, I return its value.
        if n == 1:
            return nums[0]

        # Step 2: Initialize the table. dp[i] is the best total through house i.
        dp = [0] * n
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])  # The first two houses are neighbors, so I choose one.

        # Step 3: At each remaining house, I compare taking it with skipping it.
        for i in range(2, n):
            take = nums[i] + dp[i - 2]  # Take this house and add the best total from two houses back.
            skip = dp[i - 1]            # Skip this house and keep the previous best total.
            dp[i] = max(take, skip)

        # Step 4: Return the best total across all houses.
        return dp[-1]

# Runtime: O(n) — I calculate the best total for each house once.
# Space: O(n) — The table stores one total per house.
# Mental cue: Take = current money + best two houses back. Skip = previous best. Keep the max.
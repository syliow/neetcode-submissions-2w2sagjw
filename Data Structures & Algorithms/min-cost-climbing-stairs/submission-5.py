class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # pattern: btm up approach
        n = len(cost)
        dp = [0] * (n + 1)
        # base case
        dp[n] = 0  # top of staircase so 0 cost to reach
        dp[n - 1] = 0
        # start from 2nd last
        for s in range(len(cost) - 2, -1, -1):
            # <---- prev1 , prev2
            # rmb to add current cost for the current stair
            dp[s] = cost[s] + min(dp[s + 1], dp[s + 2])
        return dp[1]

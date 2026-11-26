class Solution:
    def rob(self, nums: List[int]) -> int:
        # pattern: btm up DP
        # subproblem: we either skip first or skip last and rob everything
        n = len(nums)
        dp = [0] * n
        skipFirst = nums[1:]
        skipLast = nums[:-1]
        # L -> R
        dp[0] = 0  # rob 0 house = 0 profit
        dp[1] = nums[0]
        # start from 2
        for i in range(2, n):
            dp[i] = max(
                # skip first
                dp[i - 1],
                # skip last
                dp[i - 2] + nums[i]
            )
    
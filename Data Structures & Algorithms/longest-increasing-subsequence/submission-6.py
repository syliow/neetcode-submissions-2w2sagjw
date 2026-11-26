class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # pattern: 0 1 knapsack
        dp = [-1] * len(nums)

        def dfs(i, prev):
            # base case: out of bounds
            if i == len(nums):
                return 0
            if nums[i] <= prev:
                return 0
            # memo check
            if dp[i] != -1:
                return dp[i]
            # recursion
            res = 1
            # find longest
            res += max(dfs(i + 1, nums[i]), 1 + dfs(i + 1, nums[i]))
            dp[i] = res
            return res

        return dfs(0, float("-inf"))

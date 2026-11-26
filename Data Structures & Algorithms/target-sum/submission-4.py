class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        # pattern: dp top down memo
        # not backtracking bcs we not undo and go back
        # 2d dp = (i, remaining)
        dp = {}

        def dfs(i, remaining):
            # base case: remaining = target
            if i == len(nums):
                return 1 if remaining == 0 else 0

            # memo check
            if (i, remaining) in dp:
                return dp[(i, remaining)]
            # recursion
            res = 0
            res += dfs(i + 1, remaining + nums[i]) + dfs(i + 1, remaining - nums[i])
            dp[(i, remaining)] = res
            return res

        return dfs(0, 0)

class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        # pattern: unbounded knapsack dp
        # top down memoization
        dp = {}  # (i, total)

        def dfs(i, total):
            # base case
            if total == limit:
                return 1
            # base case: out of bounds
            if i == len(people):
                return 0
            # memo check
            if (i, total) in dp:
                return dp[(i, total)]
            # recursion
            res = 0
            # include cur or skip cur
            # max can only carry 2 people
            takeCur = 1 + dfs(i + 1, total + people[i])
            skipCur = dfs(i + 1, total)
            # min num
            res += min(takeCur, skipCur)
            dp[(i, total)] = res
            return res

        return dfs(0, 0)

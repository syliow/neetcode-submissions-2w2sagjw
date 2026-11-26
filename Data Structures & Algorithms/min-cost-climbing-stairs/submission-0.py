class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        #pattern: brute force
        #subproblem: explore either jump 1 or 2 steps
        def dfs(i):
            if i>= len(cost):
                return 0
            
            return cost[i] + min(dfs(i + 1), dfs(i + 2))
        #start from 0 and 1
        return min(dfs(0), dfs(1))
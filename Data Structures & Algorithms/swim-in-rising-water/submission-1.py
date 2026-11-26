class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        #pattern: DP, why? Find min
        #subproblem: which path has smallest cost
        ROWS, COLS = len(grid), len(grid[0])
        dp = {} #memo

        def dfs(r, c):
            #base case
            if min(r, c) < 0 or r == ROWS or c == COLS:
                return

            #memo check
            if (r, c) in dp:
                return dp[(r, c)]
            res = 0
            res = min(
                dfs(r + 1, c) or 
                dfs(r - 1, c) or 
                dfs(r, c + 1) or 
                dfs(r, c - 1)
            )
            dp[(r, c)] = res
            return res
        return dfs(0, 0)
class Solution:
    def climbStairs(self, n: int) -> int:
        #brute force: dfs
        def dfs(i):
            #base case
            if i >= n:
                return i == n
            
            #recursion: sum of both choices
            return dfs(i + 1) + dfs(i + 2)
        return dfs(0)
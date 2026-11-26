class Solution:
    def rob(self, nums: List[int]) -> int:
        #pattern: brute force (recursion)
        def dfs(i):
            #base case: out of bounds
            if i >= len(nums):
                return 0

            #rob from first to 2nd last (exclude last)
            #rob from 2nd to last (exclude first)
            return max(dfs(nums[:-2]), dfs(nums[1:]))
        return dfs(0)
class Solution:
    def rob(self, nums: List[int]) -> int:
        # pattern: brute force (recursion)
        # edge case: only 1 element
        if len(nums) == 1:
            return nums[0]

        def dfs(i, houses):
            # base case: out of bounds
            if i >= len(houses):
                return 0
            # recursion: skip or rob
            return max(dfs(i + 1, houses), houses[i] + dfs(i + 2, houses))

        # rob from first to 2nd last (exclude last)
        option1 = dfs(0, nums[:-1])
        # rob from 2nd to last (exclude first)
        option2 = dfs(0, nums[1:])

        return max(option1, option2)

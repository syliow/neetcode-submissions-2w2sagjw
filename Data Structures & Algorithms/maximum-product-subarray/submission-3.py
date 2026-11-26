class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # pattern: btm up (kadane) L -> R
        # idea: pass in both curMax and curMin
        # min * min could be huge positive

        curMin, curMax = 1, 1
        res = 1

        for num in nums:
            curMin, curMax = (
                min(num, num * curMin, num * curMax),
                max(num, num * curMin, num * curMax),
            )
            res = max(curMin, curMax)
        return res

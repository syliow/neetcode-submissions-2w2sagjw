class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # pattern: start from smallest
        numSet = set(nums)

        for num in numSet:
            if num - 1 not in numSet:
                # found smallest
                res = 0
                length = 1
                while num + length in numSet:
                    length += 1
                res = max(res, length)
            return res

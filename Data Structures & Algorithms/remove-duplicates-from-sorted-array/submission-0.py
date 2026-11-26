class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        #pattern: 2 pointer, arr already sorted
        #find dup
        l = 0
        r = l + 1

        while l < r:
            if nums[l] == nums[r]:
                nums.pop(r)
                l += 1
            else:
                print(l, r)
                l += 1
        return len(nums)
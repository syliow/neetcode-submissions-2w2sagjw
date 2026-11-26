class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        #pattern: tortoise and hare
        slow, fast = 0, 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                return slow
            
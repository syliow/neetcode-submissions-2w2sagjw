class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # pattern: arr sorted + time compelex log m + n = BS
        # idea: handle both odd and even num
        # probably swap the border num

        if nums1[-1] > nums2[0]:
            # swap
            nums1[-1], nums2[0] = nums2[0], nums1[-1]

        # handle both odd and even
        if (len(nums1) + len(nums2)) % 2 == 0:
            # even
            print(nums1[-1], nums2[0])
            median = (nums1[-1] + nums2[0]) / 2
            return median
        else:
            # odd
            return nums1[-1]

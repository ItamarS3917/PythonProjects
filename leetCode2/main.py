class Solution(object):
    def singleNonDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        arr_len = len(nums)
        start = 0
        end = arr_len

        mid = (start + end) / 2
        while start < end:
            if nums[mid - 1] == nums[mid]:
                if mid % 2 != 0:
                    start = 



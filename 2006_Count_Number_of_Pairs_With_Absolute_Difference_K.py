class Solution(object):
    def countKDifference(self, nums, k):
        c = 0
        for i in range(len(nums)):
            for j in range(len(nums)):
                if i<j and abs(nums[i]-nums[j])==k:
                    c  += 1
        return c
        
class Solution(object):
    def missingNumber(self, nums):
        x = len(nums)
        r = sum(nums)
        res = ((x*(x+1))/2)-r
        return res
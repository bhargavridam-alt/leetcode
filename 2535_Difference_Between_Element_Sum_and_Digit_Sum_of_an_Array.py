class Solution(object):
    def differenceOfSum(self, nums):
        x = sum(nums)
        y = 0
        for i in nums:
            while i>0:
                c = i%10
                y += c
                i //= 10
        return abs(x-y)
class Solution(object):
    def findMaxK(self, nums):
        c = 0
        for i in nums:
            if i>c and (-i in nums):
                c = i
        if c>0:
            return c 
        else:
            return -1
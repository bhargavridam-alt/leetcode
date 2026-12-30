class Solution(object):
    def arraySign(self, nums):
        c = 1
        for i in nums:
            c *=i
        if c>0:
            return 1
        elif c==0:
            return 0
        else:
            return -1

        
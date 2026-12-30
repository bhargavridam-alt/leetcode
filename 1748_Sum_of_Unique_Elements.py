class Solution(object):
    def sumOfUnique(self, nums):
        c = 0
        for i in nums:
            if nums.count(i)==1:
                c += i
        return c
        
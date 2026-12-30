class Solution(object):
    def sortedSquares(self, nums):
        a = []
        for i in nums:
            a.append(i**2)
        return sorted(a)
        
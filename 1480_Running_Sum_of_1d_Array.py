class Solution(object):
    def runningSum(self, nums):
        ans = []
        c = 0
        for i in nums:
            c += i
            ans.append(c)
        return ans
        
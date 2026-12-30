class Solution(object):
    def shuffle(self, nums, n):
        a = []
        for i in range(n):
            a.append(nums[i])
            a.append(nums[n+i])
        return a
class Solution(object):
    def simulateArray(self, nums, k):
        n = len(nums)
        for x in range(k):
            b = nums[:]
            for i in range(n):
                if i>0 and nums[i] > nums[i - 1]:
                    b[i] +=1
                if i<n-1 and nums[i]<=nums[i+1]:
                    b[i] -= 1
            nums = b
        return nums
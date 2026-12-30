class Solution(object):
    def maxProduct(self, nums):
        c = float("-inf")
        for i in range(len(nums)):
            for j in range(len(nums)):
                if i!=j:
                    if (nums[i]-1)*(nums[j]-1)>c:
                        c = (nums[i]-1)*(nums[j]-1)
        return c       
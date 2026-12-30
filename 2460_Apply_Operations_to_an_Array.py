class Solution(object):
    def applyOperations(self, nums):
        for i in range(len(nums)-1):
            if nums[i]==nums[i+1]:
                nums[i]=2*nums[i]
                nums[i+1]=0
                continue
        for i in nums:
            if i==0:
                nums.remove(0)
                nums.append(0)
        return nums

        
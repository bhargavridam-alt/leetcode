class Solution(object):
    def decompressRLElist(self, nums):
        x = []
        for i in range(0,len(nums)-1,2):
            for j in range(nums[i]):
                x.append(nums[i+1])
        return x




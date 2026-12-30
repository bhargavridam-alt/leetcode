class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        a = []
        for i in range(len(nums)):
            for j in range(len(nums)):
                if i!=j and nums[i]+nums[j]==target:
                    a.append(i)
                    a.append(j)
                    return a
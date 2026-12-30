class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        a = sorted(nums)
        x = []
        for i in range(2,len(nums)+1):
            if a[i-1]==a[i-2]:
                x.append(a[i-1])
        return x
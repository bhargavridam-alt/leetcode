class Solution:
    def distinctAverages(self, nums: list[int]) -> int:
        a = []
        while len(nums)!=0:
            x = float(nums.pop(nums.index(min(nums)))+nums.pop(nums.index(max(nums))))/2
            a.append(x)
        return len(set(a))
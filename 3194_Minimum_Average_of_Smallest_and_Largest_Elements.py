class Solution:
    def minimumAverage(self, nums: List[int]) -> float:
        a = []
        while len(nums)!=0:
            a.append((nums.pop(nums.index(min(nums)))+nums.pop(nums.index(max(nums))))/2)
        return min(a)


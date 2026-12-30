class Solution(object):
    def majorityElement(self, nums):
        s = set(nums)
        x = 0
        c = 0
        for i in s:
            if nums.count(i)>c:
                c = nums.count(i)
                x = i
        return x
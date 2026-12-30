class Solution(object):
    def repeatedNTimes(self, nums):
        a = set(nums)
        c = 0
        x = 0
        for i in a:
            if nums.count(i)>c:
                c = nums.count(i)
                x = i
        return x

        
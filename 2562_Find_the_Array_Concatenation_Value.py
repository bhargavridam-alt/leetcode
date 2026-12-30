class Solution(object):
    def findTheArrayConcVal(self, nums):
        a = []
        while len(nums)!=0:
            if len(nums)==1:
                a.append(str(nums[0]))
                break
            else:
                a.append(str(nums.pop(0))+str(nums.pop(-1)))
        c  = 0
        for i in a:
            c += int(i)
        return c
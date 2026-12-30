class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        c = 0
        a = []
        for i in nums:
            for j in nums:
                if i!=j and nums.index(i)!=nums.index(j):
                    if i>j:
                        c+=1
            a.append(c)
            c = 0
        return a
        
        
        
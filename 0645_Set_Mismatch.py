class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        a = set([i for i in range(1,len(nums)+1)])
        p = set(nums)
        x = []
        for i in a:
            if nums.count(i)>1:
                x.insert(0,i)
            if i not in p:
                x.append(i)
        return x

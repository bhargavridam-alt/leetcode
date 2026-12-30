class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        a = []
        x = set(nums)
        for i in range(1,len(nums)+1):
            if i not in x:
                a.append(i)

        return a
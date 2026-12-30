class Solution:
    def separateDigits(self, nums: list[int]) -> list[int]:
        ans = []
        x = []
        for i in range(len(nums)):
            ans.extend(list(str(nums[i])))
        for i in ans:
            x.append(int(i))
        return x



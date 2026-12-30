class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        a = [0]
        c = 0
        for i in range(len(nums)):
            if nums[i]==1:
                c+=1
            else:
                a.append(c)
                c = 0
        return max(max(a),c)
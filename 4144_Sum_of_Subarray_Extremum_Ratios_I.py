class Solution(object):
    def extremumRatioSum(self, nums):
        """
        :type nums: List[int]
        :rtype: float
        """
        n = len(nums)
        total_sum = 0.0
        
        for i in range(n):
            current_max = nums[i]
            current_min = nums[i]
            
            for j in range(i, n):
                if nums[j] > current_max:
                    current_max = nums[j]
                if nums[j] < current_min:
                    current_min = nums[j]
                total_sum += float(current_max) / current_min
                
        return total_sum

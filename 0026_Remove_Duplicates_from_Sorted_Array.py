class Solution(object):
    def removeDuplicates(self, nums):

        # brute force
        # k = []
        # for i in range(len(nums)):
        #     if nums[i] in k:
        #         continue
        #     else:
        #         k.append(nums[i])
        # for i in range(len(k)):
        #     nums[i]=k[i]
        # return len(k)
        

        # two pointer (optimal)
        i = 0
        for j in range(len(nums)):
            if nums[i]!=nums[j]:
                i+=1
                nums[i] = nums[j]
        return i+1 
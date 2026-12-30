class Solution(object):
    def getCommon(self, nums1, nums2):
        a = list(set(nums1) & set(nums2))
        if len(a)<1:
            return -1
        a.sort()
        return a[0]
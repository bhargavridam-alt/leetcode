class Solution(object):
    def intersect(self, nums1, nums2):
        x = []
        for i in nums1:
            if i in nums2:
                x.append(i)
                nums2.remove(i)
        return x
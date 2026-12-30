class Solution(object):
    def triangleType(self, nums):
        a = sorted(nums)
        if a[1]+a[0]>a[2]:
            if a[0]==a[1] and a[1]==a[2]:
                return "equilateral"
            elif a[0]!=a[1] and a[1]!=a[2] and a[0]!=a[2]:
                return "scalene"
            return "isosceles"
        return "none"  
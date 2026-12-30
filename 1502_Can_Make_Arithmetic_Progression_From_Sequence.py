class Solution(object):
    def canMakeArithmeticProgression(self, arr):
        a = sorted(arr)
        x = a[1]-a[0]
        for i in range(1,len(a)):
            if a[i]-a[i-1]!=x:
                return False
        return True    
        
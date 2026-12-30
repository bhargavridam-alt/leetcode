class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        s = 0
        while s<t and x<100:
            if x<70:
                s+=fastRate
            else:
                s+=slowRate
            if s>t:
                break
            x+=1
        return x
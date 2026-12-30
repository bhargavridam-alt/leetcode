class Solution:
    def arrangeCoins(self, n: int) -> int:
        c = 0
        if n==1:
            return 1
        for i in range(1,n):
                if n-i<0:
                    break
                c+=1
                n-=i
        return c

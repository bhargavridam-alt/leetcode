class Solution:
    def canAliceWin(self, n: int) -> bool:
        for i in range(10,0,-1):
            if n-i<0:
                if i%2==0:
                    return False
                return True
            n-=i
            
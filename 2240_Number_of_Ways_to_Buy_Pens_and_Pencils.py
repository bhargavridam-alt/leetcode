class Solution:
    def waysToBuyPensPencils(self, total: int, cost1: int, cost2: int) -> int:
        ans= 0
        for i in range((total//cost2)+1):
            y = (total-(cost2*i))
            ans += (y//cost1)+1
        return ans
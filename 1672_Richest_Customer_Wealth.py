class Solution(object):
    def maximumWealth(self, accounts):
        c = 0
        for i in accounts:
            if sum(i)>c:
                c = sum(i)
        return c
        
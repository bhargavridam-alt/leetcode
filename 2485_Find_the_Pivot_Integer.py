class Solution(object):
    def pivotInteger(self, n):
        a = []
        for i in range(1,n+1):
            a.append(i)
        for j in range(n):
            if sum(a[:j+1])==sum(a[j:]):
                return j+1
        return -1
        
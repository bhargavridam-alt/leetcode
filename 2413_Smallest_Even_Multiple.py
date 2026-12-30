class Solution(object):
    def smallestEvenMultiple(self, n):
        x = 0
        for i in range(1,n+1):
            for j in range(1,(2*n)+1):
                if 2*i==n*j:
                    return 2*i
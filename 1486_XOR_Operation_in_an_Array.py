class Solution(object):
    def xorOperation(self, n, start):
        var=start
        for i in range(1,n):
            var = var ^ (start + 2*i)
        return var
class Solution(object):
    def subtractProductAndSum(self, n):
        c = 0
        d = 1
        while n>0:
            x = n%10
            c += x
            d *= x
            n //= 10
        return d-c

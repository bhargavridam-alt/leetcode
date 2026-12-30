class Solution(object):
    def sumAndMultiply(self, n):
        a = []
        while n>0:
            x = n%10
            if x!=0:
                a.append(x)
            n//=10
        x = 0
        for i in range(len(a)):
            x+=10**i*a[i]
        return x*sum(a)
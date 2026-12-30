class Solution(object):
    def countKeyChanges(self, s):
        a = s.lower()
        c = 0
        for i in range(1,len(a)):
            if a[i]!=a[i-1]:
                c+=1
        return c
        
class Solution(object):
    def countDigits(self, num):
        numc=num
        c=0
        while num>0:
            last=num%10
            if numc%last==0:
                c+=1
            num//= 10
        return c
            
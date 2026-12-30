class Solution(object):
    def countEven(self, num):
        x = 0
        c = 0
        a = 0
        for i in range(1,num+1):
            while i>0:
                x = i%10
                a+=x
                i//=10
            if a%2==0:
                c+=1
            a=0
        return c
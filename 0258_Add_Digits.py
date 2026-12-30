class Solution(object):
    def addDigits(self, num):
        # while num>9:
        #     total=0
        #     while num>0:
        #         x = num%10
        #         total += x
        #         num //= 10
        #     num=total
        # return num
        if num==0:
            return 0
        return 1+(num-1)%9
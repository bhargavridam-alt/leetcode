class Solution(object):
    def plusOne(self, digits):
        s = []
        for i in digits:
            x = str(i)
            s.append(x)
        a = "".join(s)
        r = str(int(a)+1)
        g = []
        for i in r:
            g.append(int(i))
        return g
            



class Solution:
    def replaceDigits(self, s: str) -> str:
        x = list(s)
        p = []
        for i in range(0,len(x)-1,2):
            p.append(x[i])
            p.append(chr(ord(x[i])+int(x[i+1])))
        if len(x)%2!=0:
            p.append(x[-1])
        return "".join(p)
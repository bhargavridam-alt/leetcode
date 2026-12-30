class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        x = 0
        a = []
        for j in s:
            for i in range(x,len(t)):
                if j==t[i]:
                    a.append(t[i])
                    x = i+1
                    break
        return "".join(a)==s

            
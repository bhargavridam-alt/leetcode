class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        c = 0
        a = {}
        b = {}
        for i in range(len(s)):
            if s[i] not in a:
                a[s[i]] = []
            a[s[i]].append(i)
            if t[i] not in b:
                b[t[i]] = []
            b[t[i]].append(i)
        for k in a:
            for i in range(len(a[k])):
                c+=abs(a[k][i]-b[k][i])
        return c
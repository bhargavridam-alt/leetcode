class Solution(object):
    def longestCommonPrefix(self, strs):
        x = []
        a = []
        r = True
        for i in strs:
            a.append(len(i))
        for j in range(min(a)):
            for i in range(len(strs)-1):
                if strs[i][j]!=strs[i+1][j]:
                    r = False
            if r:
                x.append(strs[0][j])
            else:
                break
        return "".join(x)
class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        a = s1.split()
        b = s2.split()
        ans = []
        for i in a:
            if i not in b and a.count(i)==1:
                ans.append(i)
        for i in b:
            if i not in a and b.count(i)==1:
                ans.append(i)
        return ans
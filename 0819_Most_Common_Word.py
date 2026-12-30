class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
        x = []
        for i in paragraph:
            if i.isalpha() or i==" ":
                x.append(i.lower())
            else:
                x.append(" ")
        a = "".join(x)
        b = a.split()
        ans = ""
        s = 0
        for i in b:
            if b.count(i)>s and i not in banned:
                s = b.count(i)
                ans = i
        return ans
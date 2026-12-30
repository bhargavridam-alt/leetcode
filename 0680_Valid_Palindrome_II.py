class Solution:
    def validPalindrome(self, s: str) -> bool:
        a = list(s)
        c = 0
        if a==a[::-1]:
            return True
        for i in range(len(a)):
            c-=1
            if a[i]!=a[c]:
                x = a.pop(i)
                if a==a[::-1]:
                    return True
                else:
                    a.insert(i,x)
                    a.pop(c)
                    return a==a[::-1]
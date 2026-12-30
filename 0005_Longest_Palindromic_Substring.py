class Solution:
    def longestPalindrome(self, s: str) -> str:
        c = 0
        x = ""
        for i in range(len(s)):
            for j in range(i,len(s)):
                t = s[i:j+1]
                if t==t[::-1] and len(s[i:j+1])>c:
                    x = s[i:j+1]
                    c = len(s[i:j+1])
        return x


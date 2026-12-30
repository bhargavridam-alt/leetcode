class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        for i in range(1,len(s)):
            if s[0:i]*(s.count(s[0:i]))==s:
                return True
        return False
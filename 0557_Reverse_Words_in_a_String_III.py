class Solution(object):
    def reverseWords(self, s):
        b = [i[::-1] for i in s.split()]
        return " ".join(b)
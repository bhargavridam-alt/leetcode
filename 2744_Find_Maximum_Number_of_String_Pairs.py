class Solution(object):
    def maximumNumberOfStringPairs(self, words):
        c = 0
        for i in words:
            if i[::-1] in words and i!=i[::-1]:
                c +=1
        return c//2
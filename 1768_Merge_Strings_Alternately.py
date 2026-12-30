class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        x = []
        for i in range(max(len(word1),len(word2))):
            if i<len(word1):
                x.append(word1[i])
            if i<len(word2):
                x.append(word2[i])
        return "".join(x)
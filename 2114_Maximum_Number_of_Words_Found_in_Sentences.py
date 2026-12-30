class Solution(object):
    def mostWordsFound(self, sentences):
        x = []
        for i in sentences:
            x.append(i.count(" ")+1)
        return max(x)

        
class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        a = []
        for i in sentence:
            if i not in a:
                a.append(i)
        return len(a)==26
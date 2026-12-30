class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        for i in range(len(word)):
            if word[i]==ch:
                word = word[i:-len(word)-1:-1]+ word[i+1:]
                break
        return word
            
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        inc = True
        for i in ransomNote:
            if magazine.count(i)<ransomNote.count(i):
                inc = False
                break
        return inc
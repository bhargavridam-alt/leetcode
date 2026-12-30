class Solution(object):
    def detectCapitalUse(self, word):
            if word==word.lower():
                return True
            if word==word.title():
                return True
            for i in word:
                if i.islower():
                    return False
            return True
        
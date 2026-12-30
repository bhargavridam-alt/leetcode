class Solution(object):
    def countConsistentStrings(self, allowed, words):
        c = 0
        for i in words:
            for j in i:
                if j not in allowed:
                    break
            else:
                c+=1
        return c
        
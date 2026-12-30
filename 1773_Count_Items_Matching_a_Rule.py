class Solution(object):
    def countMatches(self, items, ruleKey, ruleValue):
        c = 0
        for i in items:
            if ruleKey=="type":
                if i[0]==ruleValue:
                    c+=1
            elif ruleKey=="color":
                if i[1]==ruleValue:
                    c+=1
            else:
                if i[2]==ruleValue:
                    c+=1
        return c

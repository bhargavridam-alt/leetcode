class Solution(object):
    def calPoints(self, ops):
        n=len(ops)
        s=[]
        for i in range(n):
            if ops[i]=="C":
                s.pop()
            elif ops[i]=="D":
                s.append(s[-1]*2)
            elif ops[i]=="+":
                s.append(s[-1]+s[-2])
            else:
                s.append(int(ops[i]))
        return sum(s)
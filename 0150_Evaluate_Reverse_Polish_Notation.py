class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        a = []
        for i in tokens:
            if i in ['+', '-', '*', '/']:
                x = int(a.pop())
                y = int(a.pop())
                if i == "+":
                    a.append(x+y)
                elif i == "-":
                    a.append(y-x)
                elif i == "/":
                    a.append(int(y/x))
                elif i == '*':
                    a.append(x * y)
            else:
                a.append(int(i))
        return a[0]
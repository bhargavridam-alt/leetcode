class Solution:
    def sumOfThree(self, num: int) -> list[int]:
        ans = []
        if num==(num//3)+((num//3)-1)+((num//3)+1):
            ans.append(((num//3)-1))
            ans.append(num//3)
            ans.append((num//3)+1)
        return ans
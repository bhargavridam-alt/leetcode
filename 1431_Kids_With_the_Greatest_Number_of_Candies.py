class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        x = max(candies)
        for i in range(len(candies)):
            if candies[i]+extraCandies>=x:
                candies[i] = True
            else:
                candies[i]= False
        return candies
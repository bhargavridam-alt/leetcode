class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        for j in range(len(prices)):
            for i in range(j+1,len(prices)):
                if prices[j]>=prices[i]:
                    prices[j] =  prices[j]-prices[i]
                    break
        return prices
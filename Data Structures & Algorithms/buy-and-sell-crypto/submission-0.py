class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        bestBuy=prices[0]
        maxProfit=0

        for i in range(1,len(prices)):
            if prices[i]>bestBuy:
                maxProfit=max(maxProfit,prices[i]-bestBuy)
            else:
                bestBuy=prices[i]


        return maxProfit

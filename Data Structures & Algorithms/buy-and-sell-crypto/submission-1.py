class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        minBuy = prices[0]

        for index, price in enumerate(prices):
            if index == 0:
                continue
            maxProfit = max(maxProfit, price - minBuy)
            minBuy = min(minBuy, price)
        
        return maxProfit
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        # buy day, sell day
        l, r = 0, 1

        while r < len(prices):
            if prices[l] < prices[r]:
                profit = prices[r] - prices[l]
                maxProfit = max(maxProfit, profit)
            else: 
                # if r is cheaper, that becomes the new buying price
                l = r
            # r always has to move to the next day
            r += 1
        return maxProfit


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        # def profit(i, total, cost, haveStock):

        #     if total < 0:
        #         return total

        #     if i >= len(prices):
        #         return total
            
        #     buy = 0

        #     if not haveStock:
        #         buy = profit(i + 1, total, prices[i], True)
            
        #     sell = 0
            
        #     if haveStock:
        #         currentProfit = prices[i] - cost
        #         if currentProfit >= 0:
        #             sell = profit(i + 1, total + currentProfit, 0, False)

        #     hold = profit(i + 1, total, cost, haveStock)
            
        #     return max(buy, sell, hold)
        
        # total = profit(0, 0, 0, False)

        total = 0
        previous = prices[0]
        for i in range(1, len(prices)):
            if prices[i] < previous:
                previous = prices[i]
            if prices[i] > previous:
                total += prices[i] - previous
                previous = prices[i]

        return total


        
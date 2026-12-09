class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        if len(prices) == 1:
            return 0
        
        buy , sell = 0 , 1
        profit = 0

        while sell < len(prices):

            if prices[buy] > prices[sell]:
                buy = sell
            else:
                curr = prices[sell] - prices[buy]
                profit = max(profit,curr)
            
            sell += 1

        return profit

        


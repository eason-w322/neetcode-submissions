class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        dp_hold = [0] * n
        dp_sold = [0] * n
        dp_cooldown = [0] * n

        dp_sold[0] = 0
        dp_hold[0] = -prices[0]
        dp_cooldown[0] = 0

        for i in range(1, n):
            dp_sold[i] = dp_hold[i-1] + prices[i]
            dp_cooldown[i] = max(dp_sold[i-1], dp_cooldown[i-1])
            dp_hold[i] = max(dp_cooldown[i-1] - prices[i], dp_hold[i-1])
        
        return max(dp_sold)





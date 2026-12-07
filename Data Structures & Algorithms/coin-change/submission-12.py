class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n = len(coins)
        dp = [[float("inf")] * (amount + 1) for _ in range(n + 1)]

        for i in range(n+1):
            dp[i][0] = 0


        for i in range(1, n + 1):
            coin = coins[i-1]
            for j in range(1, amount + 1):
                dp[i][j] = dp[i-1][j]
                if coin <= j:
                    dp[i][j] = min(dp[i][j], dp[i][j-coin] + 1)
        
        return dp[n][amount] if dp[n][amount] != float("inf") else -1
                
        

            
            

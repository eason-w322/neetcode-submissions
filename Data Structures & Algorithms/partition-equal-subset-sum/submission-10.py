class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        n = len(nums)
        if total % 2 != 0:
            return False
        target = total // 2

        dp = [[False]*(target + 1) for _ in range(n + 1)]

        for i in range(n + 1):
            dp[i][0] = True
        
        for i in range(1, n+1):
            for j in range(target+1):
                dp[i][j] = dp[i-1][j]
                val = nums[i-1]
                if val <= j:
                    dp[i][j] = dp[i][j] or dp[i-1][j-val]
        
        return dp[n][target]
            
                







        
        




class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        m = len(t)
        n = len(s)

        dp = [[0] * (m + 1) for _ in range(n + 1)]

        for i in range(n+1):
            dp[i][0] = 1

        for i in range(1, n+1):
            char_s = s[i-1]
            for j in range(1, m+1):
                dp[i][j] = dp[i-1][j]
                char_t = t[j-1]
                if char_s == char_t:
                    dp[i][j] += dp[i-1][j-1]
        
        return dp[n][m]








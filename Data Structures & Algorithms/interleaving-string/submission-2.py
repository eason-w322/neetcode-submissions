class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        n = len(s1)
        m = len(s2)
        if n + m != len(s3):
            return False
        dp = [[False] * (m + 1) for _ in range(n + 1)]

        dp[0][0] = True
        for i in range(1, n+1):
            if s1[:i] == s3[:i]:
                dp[i][0] = True
        
        for j in range(1, m+1):
            if s2[:j] == s3[:j]:
                dp[0][j] = True

        for i in range(1,n+1):
            for j in range(1,m + 1):
                dp[i][j] = (s1[i-1] == s3[i+j-1] and dp[i-1][j]) or (s2[j-1] == s3[i+j-1] and dp[i][j-1])
                
        
        return dp[n][m]

                

        
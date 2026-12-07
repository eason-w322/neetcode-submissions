class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = [0] * n

        if s[0] == "0":
            return 0

        dp[0] = 1
        if n == 1:
            return dp[0]

        if s[1] == "0" and int(s[0:2]) > 26:
            return 0
        
        elif s[1] == "0":
            dp[1] = 1
        
        elif int(s[0:2]) <= 26:
            dp[1] = 2
        elif int(s[0:2]) > 26:
            dp[1] = 1


        for i in range(2, n):
            if s[i-1] == "0" and s[i] == "0":
                return 0
            elif s[i] == "0" and int(s[i-1:i+1]) > 26:
                return 0
            elif s[i] != "0" and s[i-1] != "0" and int(s[i-1:i+1]) <= 26:
                dp[i] = dp[i-2] + dp[i-1]
            elif s[i] == "0" and s[i-1] != "0" and int(s[i-1:i+1]) <= 26:
                dp[i] = dp[i-2]
            else:
                dp[i] = dp[i-1]
        
        return dp[n-1]




        




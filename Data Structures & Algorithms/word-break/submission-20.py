class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        dp = [False] * (n + 1)
        dp[0] = True
        for i in range(1, n + 1):
            for word in wordDict:
                length = len(word)
                if length <= i and s[i-length:i] == word:
                    dp[i] = dp[i] or dp[i-length]
        
        return dp[n]




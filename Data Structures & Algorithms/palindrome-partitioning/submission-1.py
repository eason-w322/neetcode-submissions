class Solution:
    def partition(self, s: str) -> List[List[str]]:
        n = len(s)
        dp = [[False]* n for _ in range(n)]
        results = []

        for i in range(n-1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j - i <= 2 or dp[i+1][j-1]):
                    dp[i][j] = True
        
        results = []
        path = []

        def backtrack(i):
            if i == n:
                results.append(path[:])
                return         
            for j in range(i, n):
                if dp[i][j]:
                    path.append(s[i:j+1])
                    backtrack(j+1)
                    path.pop()
        backtrack(0)
        return results

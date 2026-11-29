class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = {}
        n = len(text1)
        m = len(text2)
        def solve(i, j):
            if i >= n or j >= m:
                return 0
            if (i, j) in memo:
                return memo[(i, j)]
            
            if text1[i] == text2[j]:
                result = 1 + solve(i+1, j+1)
            
            else:
                result = max(solve(i+1, j), solve(i, j + 1))
            
            memo[(i, j)] = result
            return result
        
        return solve(0, 0)
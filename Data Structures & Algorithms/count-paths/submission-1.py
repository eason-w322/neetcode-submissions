class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo = {}
        def solve(i, j):
            if i == m - 1 and j == n - 1:
                return 1
            
            if i >= m or j >= n:
                return 0 
            
            if (i, j) in memo:
                return memo[(i, j)]
            
            result = solve(i+1, j) + solve(i, j+1)
            memo[(i, j)] = result
            return result
        
        return solve(0, 0)
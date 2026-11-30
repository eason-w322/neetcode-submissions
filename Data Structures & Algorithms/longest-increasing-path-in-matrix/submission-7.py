class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        row = len(matrix)
        col = len(matrix[0])

        memo = {}
        def dfs(i, j, max_val):
            if i < 0 or i >= row or j < 0 or j >= col or matrix[i][j] == "*" or matrix[i][j] <= max_val:
                return 0
            if (i, j) in memo:
                return memo[(i, j)]
            max_val = matrix[i][j]
            matrix[i][j] = "*"
            result =  1 + max(dfs(i+1, j, max_val), dfs(i-1, j, max_val), dfs(i, j+1, max_val), dfs(i, j-1, max_val))
            memo[(i, j)] = result
            matrix[i][j] = max_val
            return result
        
        max_length = 0
        for i in range(row):
            for j in range(col):
                max_length = max(max_length, dfs(i, j, float("-inf")))
        
        return max_length



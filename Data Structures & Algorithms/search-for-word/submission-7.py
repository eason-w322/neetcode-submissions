class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        row = len(board)
        col = len(board[0])

        def dfs(i, j, substring):
            if not substring:
                return True
            if i < 0 or i >= row or j < 0 or j >= col or board[i][j] != substring[0]:
                return False
            temp = substring[0]
            board[i][j] = "*"
            result =  dfs(i + 1, j, substring[1:]) or dfs(i - 1, j, substring[1:]) or dfs(i, j + 1, substring[1:]) or dfs(i, j - 1, substring[1:])
            board[i][j] = temp
            return result
        
        for i in range(row):
            for j in range(col):
                if board[i][j] != word[0]:
                    continue
                if dfs(i, j, word):
                    return True
        
        return False

            
            

            
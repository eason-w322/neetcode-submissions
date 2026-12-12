class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [["."] * n for _ in range(n)]

        col = set()
        up_diag = set()
        down_diag = set()

        results = []
        def backtrack(r):
            if r == n:
                results.append(["".join(board[i]) for i in range(n)])
            
            for c in range(n):
                if c in col or (r - c) in down_diag or (r + c) in up_diag:
                    continue
                board[r][c] = "Q"
                col.add(c)
                up_diag.add(r+c)
                down_diag.add(r-c)
                backtrack(r+1)
                board[r][c] = "."
                col.discard(c)
                up_diag.discard(r+c)
                down_diag.discard(r-c)
        
        backtrack(0)
        return results







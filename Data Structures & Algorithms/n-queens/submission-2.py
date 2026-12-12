class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [["."] * n for _ in range(n)]

        col = set()
        diag_down = set()
        diag_up = set()

        results = []

        def backtrack(r):
            if r == n:
                results.append(["".join(i) for i in board])
            
            for c in range(n):
                if c in col or (r + c) in diag_up or (r - c) in diag_down:
                    continue
                board[r][c] = "Q"
                col.add(c)
                diag_up.add(r + c)
                diag_down.add(r - c)
                backtrack(r + 1)
                board[r][c] = "."
                col.discard(c)
                diag_up.discard(r + c)
                diag_down.discard(r - c)
        
        backtrack(0)
        return results






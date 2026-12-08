class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n = len(board)
        row_set = [set() for _ in range(n)]
        col_set = [set() for _ in range(n)]
        grid_set = [set() for _ in range(n)]

        for i in range(n):
            for j in range(n):
                if board[i][j] == ".":
                    continue
                if board[i][j] in row_set[i]:
                    return False
                if board[i][j] in col_set[j]:
                    return False
                row_set[i].add(board[i][j])
                col_set[j].add(board[i][j])

        for i in range(n):
            for x in range(i//3*3, i//3*3 + 3):
                for y in range(i%3*3, i%3*3 + 3):
                    if board[x][y] == ".":
                        continue
                    if board[x][y] in grid_set[i]:
                        return False
                    grid_set[i].add(board[x][y])
        
        return True
        
        
class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        if not board or not board[0]:
            return
        row, col = len(board), len(board[0])
        path = set()
        def dfs(r, c):
            if r < 0 or c < 0 or r >= row or c >= col:
                return False
            if board[r][c] == "X" or (r, c) in path:
                return True
            path.add((r, c))
            d1 = dfs(r + 1, c)
            d2 = dfs(r, c + 1)
            d3 = dfs(r - 1, c)
            d4 = dfs(r, c - 1)
            return d1 and d2 and d3 and d4

        for i in range(row):
            for j in range(col):
                if board[i][j] == "O":
                    path.clear()
                    if dfs(i, j):
                        for r, c in path:
                            board[r][c] = "X"
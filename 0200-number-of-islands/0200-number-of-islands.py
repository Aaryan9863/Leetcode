class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        s = set()
        ans = 0
        row, col = len(grid), len(grid[0])
        def solve(i, j):
            if i < 0 or i >= row or j < 0 or j >= col or (i, j) in s or grid[i][j] == "0":
                return False
            s.add((i, j))
            solve(i + 1, j)
            solve(i, j + 1)
            solve(i - 1, j)
            solve(i, j - 1)
        for i in range(row):
            for j in range(col):
                if grid[i][j] == "1" and (i, j) not in s:
                    ans += 1
                    solve(i, j)
        return ans
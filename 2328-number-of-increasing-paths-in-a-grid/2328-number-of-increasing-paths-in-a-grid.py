class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        #SIMILAR QUESTION AS LEETCODE 329
        #MUST REDO (DP + DFS)
        row, col = len(grid), len(grid[0])
        ans = 0
        memo = {}
        def solve(i, j, prev):
            nonlocal ans
            if i >= row or j >= col or i < 0 or j < 0 or grid[i][j] <= prev:
                return 0
            if (i, j) in memo:
                return memo[(i, j)]
            l = 1+solve(i+1, j, grid[i][j])+solve(i-1, j, grid[i][j])+solve(i, j+1, grid[i][j])+solve(i, j-1, grid[i][j])
            memo[(i, j)] = l
            return l
        for i in range(row):
            for j in range(col):
                ans = ans + solve(i, j, -1)
        return ans%(10**9 +7)
class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        #MUST REDO (DP + DFS)
        row, col = len(matrix), len(matrix[0])
        ans = 0
        memo = {}
        def solve(i, j, prev):
            nonlocal ans
            if i >= row or j >= col or i < 0 or j < 0 or matrix[i][j] <= prev:
                return 0
            if (i, j) in memo:
                return memo[(i, j)]
            l = 1 + max(
                solve(i+1, j, matrix[i][j]),
                solve(i-1, j, matrix[i][j]),
                solve(i, j+1, matrix[i][j]),
                solve(i, j-1, matrix[i][j])
            )
            memo[(i, j)] = l
            return l
        for i in range(row):
            for j in range(col):
                ans = max(ans, solve(i, j, -1))
        return ans
class Solution:
    def getMaximumGold(self, grid: List[List[int]]) -> int:
        row,col=len(grid),len(grid[0])
        s=set()
        def solve(i,j):
            if i<0 or j<0 or i>=row or j>=col or grid[i][j]==0 or (i,j) in s:
                return 0
            s.add((i,j))
            res = grid[i][j]+max(solve(i+1,j),solve(i-1,j),solve(i,j+1),solve(i,j-1))
            s.remove((i,j))
            return res
        ans = 0
        for r in range(row):
            for c in range(col):
                if grid[r][c]!=0:
                    ans=max(ans,solve(r, c))
        return ans
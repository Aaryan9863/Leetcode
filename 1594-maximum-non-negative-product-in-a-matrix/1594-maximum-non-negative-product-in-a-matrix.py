class Solution:
    def maxProductPath(self,grid:list[list[int]])->int:
        m,n=len(grid),len(grid[0])
        dp=[[None]*n for _ in range(m)]
        def solve(i,j):
            if i==m-1 and j==n-1:
                return grid[i][j],grid[i][j]
            if dp[i][j] is not None:
                return dp[i][j]
            c=[]
            if i+1<m:
                mx,mn=solve(i+1,j)
                c.extend([grid[i][j]*mx,grid[i][j]*mn])
            if j+1<n:
                mx,mn=solve(i,j+1)
                c.extend([grid[i][j]*mx,grid[i][j]*mn])
            dp[i][j]=(max(c),min(c))
            return dp[i][j]
        ans=solve(0,0)[0]
        if ans>=0:
            return ans%(10**9+7)
        else:
            return -1
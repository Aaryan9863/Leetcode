class Solution:
    def minCost(self, grid: list[list[int]]) -> int:
        #Gives (MLE)
        """
        m,n=len(grid),len(grid[0])
        @cache
        def solve(i,j,val):
            val^=grid[i][j]
            if i==m-1 and j==n-1:
                return val
            ans=float('inf')
            if i+1<m:
                ans=min(ans,solve(i+1,j,val))
            if j+1<n:
                ans=min(ans,solve(i,j+1,val))
            return ans
        return solve(0,0,0)
        """
        m,n=len(grid),len(grid[0])
        dp=[[set() for _ in range(n)] for _ in range(m)]
        dp[0][0].add(grid[0][0])
        for i in range(m):
            for j in range(n):
                for v in dp[i][j]:
                    if i+1<m:
                        dp[i+1][j].add(v^grid[i+1][j])
                    if j+1<n:
                        dp[i][j+1].add(v^grid[i][j+1])
        return min(dp[m-1][n-1])
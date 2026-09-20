class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        rows,cols=len(mat),len(mat[0])
        dp=[[float('inf')]*cols for _ in range(rows)]
        for i in range(rows):
            for j in range(cols):
                if mat[i][j]==0:
                    dp[i][j]=0
        for i in range(rows):
            for j in range(cols):
                if i>0:
                    dp[i][j]=min(dp[i][j],dp[i-1][j]+1)
                if j>0:
                    dp[i][j]=min(dp[i][j],dp[i][j-1]+1)
        for i in range(rows-1,-1,-1):
            for j in range(cols-1,-1,-1):
                if i<rows-1:
                    dp[i][j]=min(dp[i][j],dp[i+1][j]+1)
                if j<cols-1:
                    dp[i][j]=min(dp[i][j],dp[i][j+1]+1)
        return dp
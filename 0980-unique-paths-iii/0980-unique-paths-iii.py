class Solution:
    def uniquePathsIII(self, grid: list[list[int]]) -> int:
        row,col=len(grid),len(grid[0])
        start_i=start_j=total_cells=0
        for i in range(row):
            for j in range(col):
                if grid[i][j]!=-1:
                    total_cells+=1
                if grid[i][j]==1:
                    start_i,start_j=i,j
        def solve(i,j,visited):
            if i<0 or j<0 or i>=row or j>=col or grid[i][j]==-1:
                return 0
            if grid[i][j]==2:
                if visited==total_cells:
                    return 1
                else:
                    return 0
            temp=grid[i][j]
            grid[i][j]=-1
            paths=solve(i,j-1,visited+1)+solve(i-1,j,visited+1)+solve(i,j+1,visited+1)+solve(i+1,j,visited+1)
            grid[i][j]=temp
            return paths
        return solve(start_i,start_j,1)
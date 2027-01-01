class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        n=len(grid)
        if grid[0][0]==1 or grid[n-1][n-1]==1:
            return -1
        if n==1:
            return 1
        dirs=((-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1))
        grid[0][0]=1
        q=[(0,0)]
        dist=1
        target=n-1
        while q:
            nxt=[]
            dist+=1
            for r,c in q:
                for dr,dc in dirs:
                    nr=r+dr
                    nc=c+dc
                    if nr>=0 and nr<n and nc>=0 and nc<n and grid[nr][nc]==0:
                        if nr==target and nc==target:
                            return dist
                        grid[nr][nc]=1
                        nxt.append((nr,nc))
            q=nxt
        return -1
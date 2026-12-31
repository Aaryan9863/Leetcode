class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m=len(grid)
        n=len(grid[0])
        q=[]
        fresh=0
        for r in range(m):
            for c in range(n):
                if grid[r][c]==2:
                    q.append((r,c))
                elif grid[r][c]==1:
                    fresh+=1
        if fresh==0:
            return 0
        dirs=((-1,0),(1,0),(0,-1),(0,1))
        minutes=0
        while q and fresh>0:
            nxt=[]
            for r,c in q:
                for dr,dc in dirs:
                    nr=r+dr
                    nc=c+dc
                    if nr>=0 and nr<m and nc>=0 and nc<n and grid[nr][nc]==1:
                        grid[nr][nc]=2
                        fresh-=1
                        nxt.append((nr,nc))
            q=nxt
            minutes+=1
        if fresh>0:
            return -1
        return minutes
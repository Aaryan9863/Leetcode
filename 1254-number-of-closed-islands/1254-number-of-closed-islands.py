class Solution:
    def closedIsland(self, grid: list[list[int]]) -> int:
        if not grid or not grid[0]:
            return 0  
        rows,cols=len(grid),len(grid[0])
        visited=set()
        def dfs(r,c):
            if r<0 or c<0 or r>=rows or c>=cols:
                return False
            if grid[r][c]==1 or (r,c) in visited:
                return True
            visited.add((r,c))
            left=dfs(r-1,c)
            right=dfs(r+1,c)
            up=dfs(r,c-1)
            down=dfs(r,c+1)
            return left and right and up and down
        count=0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==0 and (r,c) not in visited:
                    if dfs(r,c):
                        count+=1    
        return count
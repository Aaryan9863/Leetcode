class Solution:
    def lastVisitedCell(self, grid: list[list[str]]) -> list[int]:
        m,n=len(grid),len(grid[0])
        r,c=0,0
        visited={(0,0)}
        while True:
            direction=grid[r][c]
            nr,nc=r,c
            if direction=="L":
                nc-=1
            elif direction=="R":
                nc+=1
            elif direction=="U":
                nr-=1
            elif direction=="D":
                nr+=1
            if not(0<=nr<m and 0<=nc<n) or (nr,nc) in visited:
                break
            r,c=nr,nc
            visited.add((r,c))
        return [r,c]


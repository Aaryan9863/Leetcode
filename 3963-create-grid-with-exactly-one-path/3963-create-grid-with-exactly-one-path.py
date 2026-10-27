class Solution:
    def createGrid(self, m: int, n: int) -> list[str]:
        grid1=["."*n]
        grid2=["#"*(n-1) +"."]
        for i in range(m-1):
            grid1+=grid2
        return grid1

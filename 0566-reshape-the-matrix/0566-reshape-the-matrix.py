class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
        m,n=len(mat),len(mat[0])
        if m*n!=r*c:
            return mat
        ans=[[-1]*c for i in range(r)]
        x,y=0,0
        for i in range(m):
            for j in range(n):
                ans[x][y]=mat[i][j]
                y+=1
                if y==c:
                    y=0
                    x+=1
        return ans
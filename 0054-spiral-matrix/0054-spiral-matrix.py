class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        row=len(matrix)
        col=len(matrix[0])
        up,down,right,left=0,row-1,col-1,0
        ans=[]
        num=0
        d="r"
        while num<col*row:
            if d=="r":
                for i in range(left,right+1):
                    ans.append(matrix[up][i])
                    num+=1
                d="d"
                up+=1
            elif d=="d":
                for i in range(up,down+1):
                    ans.append(matrix[i][right])
                    num+=1
                d="l"
                right-=1
            elif d=="l":
                for i in range(right,left-1,-1):
                    ans.append(matrix[down][i])
                    num+=1
                d="u"
                down-=1
            elif d=="u":
                for i in range(down,up-1,-1):
                    ans.append(matrix[i][left])
                    num+=1
                d="r"
                left+=1
        return ans
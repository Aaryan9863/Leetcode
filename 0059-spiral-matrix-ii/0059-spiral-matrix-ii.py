class Solution:
    def generateMatrix(self, n: int) -> List[List[int]]:
        up,down,right,left=0,n-1,n-1,0
        ans=[[None]*n for i in range(n)]
        num=1
        d="r"
        while num<=n*n:
            if d=="r":
                for i in range(left,right+1):
                    ans[up][i]=num
                    num+=1
                d="d"
                up+=1
            elif d=="d":
                for i in range(up,down+1):
                    ans[i][right]=num
                    num+=1
                d="l"
                right-=1
            elif d=="l":
                for i in range(right,left-1,-1):
                    ans[down][i]=num
                    num+=1
                d="u"
                down-=1
            elif d=="u":
                for i in range(down,up-1,-1):
                    ans[i][left]=num
                    num+=1
                d="r"
                left+=1
        return ans

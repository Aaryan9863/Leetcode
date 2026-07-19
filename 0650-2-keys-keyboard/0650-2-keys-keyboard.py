class Solution:
    def minSteps(self, n: int) -> int:
        dp={}
        def solve(l,copylen):
            if l==n:
                return 0
            if l>n:
                return float('inf')
            if (l,copylen) in dp:
                return dp[(l,copylen)]
            res=float('inf')
            if l>copylen:
                res=min(res,1+solve(l,l))
            if copylen>0:
                res=min(res,1+solve(l+copylen,copylen))
            dp[(l,copylen)]=res
            return dp[(l,copylen)]
        return solve(1,0)
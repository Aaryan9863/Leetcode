class Solution:
    def minSteps(self, n: int) -> int:
        if n==1:
            return 0
        dp={}
        def solve(l,copylen):
            if l==n:
                return 0
            if l>n:
                return float('inf')
            if (l,copylen) in dp:
                return dp[(l,copylen)]
            copy=2+solve(l+l,l)
            paste=1+solve(l+copylen,copylen)
            dp[(l,copylen)]= min(copy,paste)
            return dp[(l,copylen)]
        return solve(1,1)+1

        
class Solution:
    def numSquares(self, n: int) -> int:
        dp = [-1]*(n + 1)
        def solve(n):
            if n==0:
                return 0
            if dp[n]!=-1:
                return dp[n]
            ans=float('inf')
            i=1
            while i*i<=n:
                ans=min(ans,1+solve(n-i*i))
                i+=1
            dp[n]=ans
            return dp[n]
        return solve(n)
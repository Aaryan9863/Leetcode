class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        size=len(s)
        dp=[[-1]*size for i in range(size)]
        def solve(s,i,j):
            if i>j:
                return 0
            if dp[i][j]!=-1:
                return dp[i][j]
            elif i==j:
                return 1
            elif s[i]==s[j]:
                dp[i][j]= 2+solve(s,i+1,j-1)
            else:
                dp[i][j]= max(solve(s,i+1,j),solve(s,i,j-1))
            return dp[i][j]
        return solve(s,0,size-1)
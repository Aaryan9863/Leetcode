class Solution:
    def minDifficulty(self, jobDifficulty: List[int], d: int) -> int:
        size = len(jobDifficulty)
        if d > size:
            return -1
        dp = [[-1]*(d+1) for i in range(size+1)]
        def solve(i, d):
            if d==1:
                return max(jobDifficulty[i:])
            if dp[i][d]!=-1:
                return dp[i][d]
            res=float('inf')
            maxval=0
            for j in range(i,size-d+1):
                maxval = max(maxval,jobDifficulty[j])
                ans1 = maxval+solve(j+1,d-1)
                res = min(res,ans1)
            dp[i][d]=res
            return res
        return solve(0,d)
class Solution:
    def checkRecord(self, n: int) -> int:
        #DP (Gives Memory Limit Exceeded)
        """
        MOD = 10**9 + 7
        memo = {}
        def solve(N, a, l):
            if a>=2:
                return 0
            if l>=3:
                return 0
            if N==n:
                return 1
            state=(N,a,l)
            if state in memo:
                return memo[state]
            present = solve(N+1,a,0)
            absent = solve(N+1,a+1,0)
            late = solve(N+1,a,l+1)
            memo[state]=(present+absent+late)%MOD
            return memo[state]
        return solve(0,0,0)
        """
        #Optimized
        MOD = 10**9 + 7
        dp = [[0] * 3 for _ in range(2)]
        dp[0][0] = 1 
        for _ in range(n):
            next_dp = [[0] * 3 for _ in range(2)]
            for a in range(2):
                for l in range(3):
                    if dp[a][l] == 0:
                        continue
                    next_dp[a][0] = (next_dp[a][0] + dp[a][l]) % MOD
                    if a == 0:
                        next_dp[1][0] = (next_dp[1][0] + dp[a][l]) % MOD
                    if l < 2:
                        next_dp[a][l + 1] = (next_dp[a][l + 1] + dp[a][l]) % MOD
            dp = next_dp
        return sum(sum(row) for row in dp) % MOD
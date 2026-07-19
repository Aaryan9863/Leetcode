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
        memo = [[[-1] * 3 for _ in range(2)] for _ in range(n + 1)]
        def solve(N, a, l):
            if a >= 2:
                return 0
            if l >= 3:
                return 0
            if N == n:
                return 1
            if memo[N][a][l] != -1:
                return memo[N][a][l]
            present = solve(N + 1, a, 0)
            absent = solve(N + 1, a + 1, 0)
            late = solve(N + 1, a, l + 1)
            memo[N][a][l] = (present + absent + late) % MOD
            return memo[N][a][l]
        return solve(0, 0, 0)
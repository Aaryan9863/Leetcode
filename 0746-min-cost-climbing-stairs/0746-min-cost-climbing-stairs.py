class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        size=len(cost)
        dp=[-1]*size
        def solve(i):
            if i>=size:
                return 0
            if dp[i]!=-1:
                return dp[i]
            one=cost[i]+solve(i+1)
            two=cost[i]+solve(i+2)
            dp[i]=min(one,two)
            return dp[i]
        return min(solve(0),solve(1))
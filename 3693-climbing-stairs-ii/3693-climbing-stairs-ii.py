class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        dp = [-1] * (n + 1)
        costs = [0] + costs
        def solve(i):
            if i == n:
                return 0
            if dp[i] != -1:
                return dp[i]
            min_cost = float('inf')
            for jump in [1, 2, 3]:
                if i + jump <= n:
                    min_cost = min(min_cost, costs[i + jump] + (jump * jump) + solve(i + jump))
            dp[i] = min_cost
            return dp[i]
        return solve(0)
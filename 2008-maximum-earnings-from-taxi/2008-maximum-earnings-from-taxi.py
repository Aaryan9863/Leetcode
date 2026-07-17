class Solution:
    def maxTaxiEarnings(self, n: int, rides: list[list[int]]) -> int:
        rides.sort(key=lambda x: x[0])
        size = len(rides)
        memo = {}
        def solve(i):
            if i >= size:
                return 0
            if i in memo:
                return memo[i]
            not_take = solve(i + 1)
            l, r = i + 1, size - 1
            nxt = size
            while l <= r:
                mid = l + (r - l) // 2
                if rides[mid][0] >= rides[i][1]:
                    nxt = mid
                    r = mid - 1
                else:
                    l = mid + 1
            current_earning = (rides[i][1] - rides[i][0]) + rides[i][2]
            take = current_earning + solve(nxt)
            memo[i] = max(take, not_take)
            return memo[i]
        return solve(0)
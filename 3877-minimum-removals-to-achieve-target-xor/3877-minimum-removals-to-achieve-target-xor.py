class Solution:
    def minRemovals(self, nums: List[int], target: int) -> int:
        size = len(nums)
        memo = {}
        def solve(i, xor):
            if (i, xor) in memo:
                return memo[(i, xor)]
            if i == size:
                if xor == target:
                    return 0
                else:
                    return float('inf')
            ans = float('inf')
            not_take = 1 + solve(i + 1, xor)
            take = solve(i + 1, xor ^ nums[i])
            memo[(i, xor)] = min(take, not_take)
            return memo[(i, xor)]
        result = solve(0, 0)
        if result == float('inf'):
            return -1
        else:
            return result
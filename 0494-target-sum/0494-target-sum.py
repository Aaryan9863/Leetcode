class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        """
        Method 1 (Backtrack) (Will give TLE)
        ans = 0
        n = len(nums)
        def backtrack(i,curr):
            nonlocal ans
            if i == n:
                if curr == target:
                    ans += 1
                return
            backtrack(i+1,curr+nums[i])
            backtrack(i+1,curr-nums[i])
            
        backtrack(0, 0)
        return ans
        """
        #Method 2(DP)
        #Copied from gemini 😭 (Must Redo)
        n = len(nums)
        tsum = sum(nums)
        if abs(target) > tsum:
            return 0
        rows = n + 1
        cols = 2 * tsum + 1
        memo = [[-1] * cols for i in range(rows)]
        def backtrack(i, curr):
            if i == n:
                if curr == target:
                    return 1
                else:
                    return 0
            col_index = curr + tsum
            if memo[i][col_index] != -1:
                return memo[i][col_index]
            add = backtrack(i + 1, curr + nums[i])
            sub = backtrack(i + 1, curr - nums[i])
            memo[i][col_index] = add + sub
            return memo[i][col_index]
        return backtrack(0, 0)
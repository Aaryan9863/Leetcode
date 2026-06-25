class Solution:
    def numSubarraysWithSum(self, nums: List[int], goal: int) -> int:
        def helper(target):
            if target < 0:
                return 0
            l, s, ans = 0, 0, 0
            for r in range(len(nums)):
                s += nums[r]
                while s > target:
                    s -= nums[l]
                    l += 1
                ans += r - l + 1 
            return ans
        return helper(goal) - helper(goal - 1)
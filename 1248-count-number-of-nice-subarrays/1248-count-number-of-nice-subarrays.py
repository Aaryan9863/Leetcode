class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        def helper(target):
            if target < 0:
                return 0
            l, s, ans = 0, 0, 0
            for r in range(len(nums)):
                s += nums[r]%2
                while s > target:
                    s -= nums[l]%2
                    l += 1
                ans += r - l + 1 
            return ans
        return helper(k) - helper(k-1)
        
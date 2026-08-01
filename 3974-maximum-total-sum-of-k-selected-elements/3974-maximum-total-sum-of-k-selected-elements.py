class Solution:
    def maxSum(self, nums: list[int], k: int, mul: int) -> int:
        nums.sort()
        size=len(nums)
        i=size-1
        ans=0
        while i>=size-k:
            if mul*nums[i]<nums[i] or mul==0:
                ans+=nums[i]
            else:
                ans+=(mul*nums[i])
                mul-=1
            i-=1
        return ans
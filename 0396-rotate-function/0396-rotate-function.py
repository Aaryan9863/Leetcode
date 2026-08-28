class Solution:
    def maxRotateFunction(self, nums: List[int]) -> int:
        size=len(nums)
        total_sum=0
        curr=0
        for i in range(size):
            total_sum+=nums[i]
            curr+=i*nums[i]
        ans=curr
        for i in range(1,size):
            curr+=total_sum- size*nums[size-i]
            ans=max(ans,curr)
        return ans
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        ans=0
        maxval=nums[0]
        for i in range(1,len(nums)):
            ans=max(ans,(maxval-1)*(nums[i]-1))
            maxval=max(maxval,nums[i])
        return ans
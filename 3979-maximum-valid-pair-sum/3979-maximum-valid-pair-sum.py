class Solution:
    def maxValidPairSum(self, nums: list[int], k: int) -> int:
        #Suffix-Max Method
        n=len(nums)
        mxarr=[0]*n
        mx=0
        for i in range(n-1,-1,-1):
            if i==n-1:
                mx=nums[i]
            else:
                mx=max(mx,nums[i])
            mxarr[i]=mx
        ans=0
        for i in range(n):
            if i+k>=n:
                break
            ans=max(ans,nums[i]+mxarr[i+k])
        return ans
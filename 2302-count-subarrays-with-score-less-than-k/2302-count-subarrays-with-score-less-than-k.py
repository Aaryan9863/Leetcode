class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        l,r=0,0
        sm=0
        ans=0
        size=len(nums)
        while r<size:
            sm+=nums[r]
            while l<=r and sm*(r-l+1)>=k:
                sm-=nums[l]
                l+=1
            ans+=r-l+1 
            r+=1
        return ans
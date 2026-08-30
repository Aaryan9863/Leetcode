class Solution:
    def minimumDeletions(self, nums: List[int]) -> int:
        mx,mxi=float('-inf'),0
        mn,mni=float('inf'),0
        size=len(nums)
        for i in range(size):
            if nums[i]<mn:
                mn=nums[i]
                mni=i
            if nums[i]>mx:
                mx=nums[i]
                mxi=i
        left=min(mxi,mni)
        right=max(mxi,mni)
        return min(right+1,size-left,left+1+size-right)

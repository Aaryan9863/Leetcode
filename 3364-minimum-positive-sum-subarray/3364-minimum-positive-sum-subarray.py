class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        ans=float('inf')
        size=len(nums)
        for i in range(size):
            for j in range(l,r+1):
                if i+j<=size:
                    sm=sum(nums[i:i+j])
                    if sm>0:
                        ans=min(ans,sm)        
        if ans==float('inf'):
            return -1
        return ans
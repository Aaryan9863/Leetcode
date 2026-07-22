class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        size=len(nums)
        if size==k:
            return sum(nums)/k
        l,r=0,k-1
        s=sum(nums[:k])
        ans=s/k
        while r<size:
            ans=max(ans,s/k)
            r+=1
            if r<size:
                s=s-nums[l]+nums[r]
            l+=1
        return ans
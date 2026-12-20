class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        hm={}
        ans=0
        for i in nums:
            if i not in hm:
                hm[i]=1
            else:
                hm[i]+=1
            if hm[i]>1:
                ans+=1
        return ans
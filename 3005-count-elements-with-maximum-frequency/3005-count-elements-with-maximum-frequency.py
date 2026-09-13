class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        hm={}
        ans=0
        mx=-1
        for i in nums:
            if i not in hm:
                hm[i]=1
            else:
                hm[i]+=1
            mx=max(mx,hm[i])
        for i in hm:
            if hm[i]==mx:
                ans+=mx
        return ans
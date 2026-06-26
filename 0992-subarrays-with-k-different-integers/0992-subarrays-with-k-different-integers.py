class Solution:
    def subarraysWithKDistinct(self, nums: List[int], k: int) -> int:
        l,r=0,0
        ans=0
        hm={}
        size=len(nums)
        length=0
        prefix=0 
        while r<size:
            if nums[r] not in hm:
                hm[nums[r]]=1
                length+=1
            elif nums[r] in hm:
                hm[nums[r]]+=1
            while length>k:
                hm[nums[l]]-=1
                if hm[nums[l]]==0:
                    hm.pop(nums[l])
                    length-=1
                l+=1
                prefix=0 
            if length==k:
                while hm[nums[l]] > 1:
                    hm[nums[l]] -= 1
                    l += 1
                    prefix += 1 
                ans += 1 + prefix 
            r+=1
        return ans
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        l,r=0,0
        maxval=0
        size=len(nums)
        cnt0=0
        while r<size:
            if nums[r]==0:
                cnt0+=1
            while cnt0>1:
                if nums[l]==0:
                    cnt0-=1
                l+=1
            maxval=max(maxval,r-l)
            r+=1
        return maxval
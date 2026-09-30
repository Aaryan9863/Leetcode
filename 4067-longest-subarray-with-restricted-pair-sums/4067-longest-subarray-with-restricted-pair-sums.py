class Solution:
    def maxSubarray(self,nums:list[int])->int:
        l=0
        max_len=0
        for r,x in enumerate(nums):
            seen=set()
            for j in range(r-1,l-1,-1):
                y=nums[j]
                if(x-y in seen)or(x+y in seen)or(y-x in seen):
                    l=j+1
                    break
                seen.add(y)
            max_len=max(max_len,r-l+1)
        return max_len
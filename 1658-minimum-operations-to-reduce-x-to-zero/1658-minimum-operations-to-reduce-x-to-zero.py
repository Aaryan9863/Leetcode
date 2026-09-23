class Solution:
    def minOperations(self,nums:List[int],x:int)->int:
        t=sum(nums)-x
        if t<0:
            return-1
        if t==0:
            return len(nums)
        n=len(nums)
        ml=-1
        cs=0
        l=0
        for r in range(n):
            cs+=nums[r]
            while cs>t and l<=r:
                cs-=nums[l]
                l+=1
            if cs==t:
                ml=max(ml,r-l+1)
        if ml!=-1:
            return n-ml
        else:
            return-1
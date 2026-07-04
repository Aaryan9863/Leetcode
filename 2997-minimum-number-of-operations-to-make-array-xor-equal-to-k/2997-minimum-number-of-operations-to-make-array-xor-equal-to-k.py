class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        #First Solution
        """
        prefix=nums[0]
        ans=0
        for i in range(1,len(nums)):
            prefix^=nums[i]
        while prefix!=0 or k!=0:
            if prefix&1!=k&1:
                ans+=1
            prefix>>=1
            k>>=1
        return ans
        """
        #More Optimized
        x = 0
        for i in nums:
            x ^= i
        t = x ^ k
        op = 0
        while t:
            t = t & (t - 1)
            op += 1
        return op
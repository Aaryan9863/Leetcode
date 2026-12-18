class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n=len(nums)
        pn=[0]*(n+1)
        pc=[0]*(n+1)
        for i in range(n):
            pn[i+1]=pn[i]+nums[i]
            pc[i+1]=pc[i]+cost[i]
        dp=[0]*(n+1)
        for i in range(1,n+1):
            best=pn[i]*pc[i]+k*pc[n]
            for j in range(1,i):
                val=dp[j]+pn[i]*(pc[i]-pc[j])+k*(pc[n]-pc[j])
                if val<best:
                    best=val
            dp[i]=best
        return dp[n]
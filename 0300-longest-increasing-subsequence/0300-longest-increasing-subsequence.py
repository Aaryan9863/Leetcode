class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        #Recursion (TC=n*2^n will give TLE)
        """
        res=0
        size=len(nums)
        def solve(i,ans,prev):
            nonlocal res
            if i>=size:
                res=max(res,ans) 
                return
            elif nums[i]>prev:
                solve(i+1,ans+1,nums[i])
            solve(i+1,ans,prev)
        for i in range(size):
            solve(i,1,nums[i])
        return res
        """
        #Using DP
        if not nums:
            return 0
        dp=[1]*len(nums)
        for i in range(len(nums)):
            for j in range(i):
                if nums[j]<nums[i]:
                    dp[i]=max(dp[i],dp[j]+1)
        return max(dp)
        
class Solution:
    def countMaxOrSubsets(self, nums: List[int]) -> int:
        maxi=0
        ans=0
        k=len(nums)
        for i in nums:
            maxi|=i
        def solve(i,nums,res,maxi):
            nonlocal ans
            if i>=k:
                return
            temp=res
            res=res|nums[i]
            if res==maxi:
                ans+=1
            solve(i+1,nums,res,maxi)
            solve(i+1,nums,temp,maxi)
            return ans
        return solve(0,nums,0,maxi)
class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        n=len(nums)
        t=[num*num for num in nums]
        t.sort()
        ans=0
        for i in range (n//2):
            ans-=t[i]
        for i in range (n//2,n):
            ans+=t[i]
        return ans
         
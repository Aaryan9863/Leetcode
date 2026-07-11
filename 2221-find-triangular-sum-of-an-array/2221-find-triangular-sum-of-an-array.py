class Solution:
    def triangularSum(self, nums: List[int]) -> int:
        last=nums
        for i in range(len(nums)-1,0,-1):
            res=[0]*i
            for i in range(i):
                res[i]=(last[i]+last[i+1])%10
            last=res
        return last[0]
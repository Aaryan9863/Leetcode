class Solution:
    def canMakeEqual(self, nums: List[int], k: int) -> bool:
        def  solve(nums,target):
            steps=0
            size=len(nums)
            for i in range(size-1):
                if nums[i]!=target:
                    nums[i]*=-1
                    nums[i+1]*=-1
                    steps+=1
            if nums[size-1]!=target:
                return 10**5 +1
            return steps
        return k>=min(solve(nums[:],-1),solve(nums[:],1))
        
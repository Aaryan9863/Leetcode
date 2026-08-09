class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        #Without Extra Space
        size=len(nums)
        for i in range(size):
            if nums[i]<=0 or nums[i]>size:
                nums[i]=0
        for i in range(size):
            val=abs(nums[i])
            if 1<=val<=size:
                if nums[val-1]==0:
                    nums[val-1]=-(size+1)
                elif nums[val-1]>0:
                    nums[val-1]=-nums[val-1]
        for i in range(size):
            if nums[i]>=0:
                return i+1
        return size+1

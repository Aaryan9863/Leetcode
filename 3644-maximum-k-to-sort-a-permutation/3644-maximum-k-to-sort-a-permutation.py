class Solution:
    def sortPermutation(self, nums: List[int]) -> int:
        ans=-1
        size=len(nums)
        for i in range(size):
            if nums[i]!=i:
                ans=ans&(nums[i]&i)
        if ans==-1:
            return 0
        else:
            return ans
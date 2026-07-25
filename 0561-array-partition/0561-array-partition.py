class Solution:
    def arrayPairSum(self, nums: List[int]) -> int:
        i=len(nums)-2
        nums.sort()
        ans=0
        while i>=0:
            ans+=nums[i]
            i-=2
        return ans

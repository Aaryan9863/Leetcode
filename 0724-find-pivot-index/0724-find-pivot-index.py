class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        s=sum(nums)
        ans=0
        size=len(nums)
        for i in range(size):
            if ans+nums[i]+ans==s:
                return i
            ans+=nums[i]
        return -1
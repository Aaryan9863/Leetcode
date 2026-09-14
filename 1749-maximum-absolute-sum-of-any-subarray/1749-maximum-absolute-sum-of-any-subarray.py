class Solution:
    def maxAbsoluteSum(self, nums: List[int]) -> int:
        prefix=[0]
        size=len(nums)
        for i in range(size):
            prefix.append(nums[i]+prefix[-1])
        return max(prefix)-min(prefix)
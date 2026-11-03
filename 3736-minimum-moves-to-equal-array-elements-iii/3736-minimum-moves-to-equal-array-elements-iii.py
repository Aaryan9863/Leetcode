class Solution:
    def minMoves(self, nums: List[int]) -> int:
        maxnum=max(nums)
        ans=0
        for i in nums:
            ans=maxnum-i+ans
        return ans
        
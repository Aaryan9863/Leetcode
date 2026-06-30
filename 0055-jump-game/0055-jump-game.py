class Solution:
    def canJump(self, nums: List[int]) -> bool:
        r=0
        l=len(nums)
        for i in range(l):
            if r<i:
                return False
            r=max(r,i+nums[i])
        return True
        
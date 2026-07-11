class Solution:
    def triangularSum(self, nums: List[int]) -> int:
        l = len(nums)
        while l > 0:
            s = 0
            for i in range(l-1):
                nums[i] = (nums[i] + nums[i+1]) % 10
            l-=1
        return nums[0]
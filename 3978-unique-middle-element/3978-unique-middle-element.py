class Solution:
    def isMiddleElementUnique(self, nums: list[int]) -> bool:
        size=len(nums)
        mid=nums[size//2]
        for i in range(size):
            if nums[i]==mid and i!=size//2:
                return False
        return True
        
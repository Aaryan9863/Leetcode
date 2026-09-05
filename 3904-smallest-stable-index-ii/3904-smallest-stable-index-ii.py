class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        arr1=[nums[0]]*len(nums)
        arr2=[nums[-1]]*len(nums)
        for i in range(len(nums)-1):
            arr1[i+1]=max(arr1[i],nums[i+1])
        for i in range(len(nums)-1,0,-1):
            arr2[i-1]=min(arr2[i],nums[i-1])
        for i in range(len(nums)):
            if arr1[i]-arr2[i]<=k:
                return i
        return -1
            


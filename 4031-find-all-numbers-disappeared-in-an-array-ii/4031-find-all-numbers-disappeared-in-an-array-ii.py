class Solution:
    def findDisappearedNumbers(self, nums: list[int], lower: int, upper: int) -> list[list[int]]:
        l=lower
        nums.sort()
        ans=[]
        size=len(nums)
        for i in range(size):
            if nums[i]>upper:
                break
            if nums[i]>=l:
                if nums[i]>l:
                    ans.append([l,nums[i]-1])
                l=nums[i]+1
        if l<=upper:
            ans.append([l,upper])
        return ans
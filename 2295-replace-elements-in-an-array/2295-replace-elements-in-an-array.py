class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        hm={}
        size=len(nums)
        size2=len(operations)
        for i in range(size):
            hm[nums[i]]=i
        for i in range(size2):
            hm[operations[i][1]]=hm[operations[i][0]]
            hm.pop(operations[i][0])
        for i in hm:
            nums[hm[i]]=i
        return nums